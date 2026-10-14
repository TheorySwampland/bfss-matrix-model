# Current of the later Clifford transport

The forty-first-batch [scalar continuity theorem](stopped-cut-current.md) permits smooth auxiliary coefficients in the remaining original first-cut current, with perturbative comparison error. It preserves every map and coefficient vector used here. The stopped/free principal reduction and actual cross-cut compatibility remain open.

## Result and scope

The later-suffix Clifford current retained in [Actual transport of the angular row](stopped-angular-transport.md), equations (26)–(28), is perturbative on the actual coefficient range. Its pointwise Clifford transport defect is not assigned a better radius weight. Instead, compression with the actual even fast section expresses the leading defect as the Clifford derivative of a scalar with weight three-halves. A charge integration by parts controls the current of that derivative without taking a spectral Hessian or differentiating a source.

For the same $0<\tau<1/4$, the original massive band, and the existing polynomial floors with $R\ge\tau^{-2/3}$, the new bound is

$$
\boxed{
|\mathcal J_{{\rm Cl},k}|
\le P_N\left(\tau^{1/4}q^2+\frac q{\tau R}\right)M^2.
}
\tag{1}
$$

Here and below $P_N$ is an enlarged polynomial in $N,\delta^{-1}$, with the original fixed-profile and massive-band constants allowed. Consequently the preceding actual transport identity becomes

$$
\boxed{
\mathcal J_{{\rm ang},k}
=\mathcal J_{{\rm cut},k}(\tau)
+O\!\left(P_N\left[\tau^{1/4}q^2+\frac q{\tau R}\right]M^2\right).
}
\tag{2}
$$

The current $\mathcal J_{{\rm cut},k}(\tau)$ is exactly the previously constructed first-cut current, with both its stopped and descendant-free derivatives retained. This note does not bound that current by stopped energy and does not remove its collision remainder. In particular, the finite-mass point-spectrum question remains open.

This is a fortieth-batch derivation, pending independent review. The entry was reread in full. Only this new note is changed. The inputs are the original maps and scalar transport in [Actual transport of the angular row](stopped-angular-transport.md), the copied discard in [Forced child fast source](forced-child-fast-source.md), the all-form suffix estimate in [Adaptive physical forest frame](adaptive-forest-frame.md), and the exact sliced symbol in [Ordered line remainder row](block-line-row.md). The common section and its first parameter derivative are those of [Smooth common fast band](common-fast-band.md). No unchanged preceding proof is independently reviewed here.

## Intermediate actual row

Fix the original first cut $c=(e,h)$ and identify only its duplicate original decorations $\nu$ with identical actual partial suffixes, as in (3) of the transport note. At an intermediate suffix stage write

$$
v_j=H_j^{\rm pre}\Gamma_cw,
\qquad
\eta_{j,\nu}=H_j^{\rm pre}\Gamma_ca_{c\nu}w,
\qquad
a_{j,\nu}=a_{c\nu}\circ E_j,
\qquad
h_{j,\alpha,\nu}=c_\alpha(da_{j,\nu}).
\tag{3}
$$

The notation includes the actual partial-suffix component. Every original decoration remains in the sums. No two distinct cuts or distinct canonical products are identified. The common vector $v_j$ is used only as a Hilbert-space vector; no canonical graph assertion is made for it.

The scalar transport proof applies to every partial suffix, not just the last one. Thus, with $e_{j,\nu}=\eta_{j,\nu}-a_{j,\nu}v_j$,

$$
\|\Omega_j^{3/2}e_j\|\le P_NM,
\qquad
\|v_j\|\le P_NM.
\tag{4}
$$

Put $p_j=\sum_\nu a_{j,\nu}^2$. The same Glaeser estimate gives

$$
\|(\Omega_jh_{j,\alpha,\nu})_\nu\|
\le P_Np_j^{1/4},
\qquad
|dp_j|\le P_N\Omega_j^{-1}p_j^{3/4}.
\tag{5}
$$

All these bounds are used on the inherited marked exterior support. The original marked radius remains comparable from below to $\delta\Omega_j$, because the total squared radius removed by the actual gates is at most $4N$. Scalar extensions near the marked origin can therefore be made without changing any vector under consideration.

Use precisely the bounded synthesis from the preceding transport note, now at this intermediate stage:

$$
b_\tau(p)=\frac{\beta(p/\tau)}p,
\qquad
v_{j,\tau}=b_\tau(p_j)\sum_\nu a_{j,\nu}\eta_{j,\nu}.
\tag{6}
$$

The definition is zero near $p=0$. The actual intermediate rows have their canonical forced equations with a one-power weighted source, by the recursive source theorem. Applying the complete canonical charge to (6), using only (5) and the first derivative of the scalar synthesis row, gives

$$
\boxed{
\begin{aligned}
\|v_{j,\tau}\|&\le\tau^{-1/2}M,\\
T^{(j)}_\alpha v_{j,\tau}
&=qv_{j,\tau}\Gamma_\alpha+g_{j,\tau,\alpha},\\
\|\Omega_jg_{j,\tau}\|_{\rm rms}
&\le P_N\tau^{-3/4}M.
\end{aligned}
}
\tag{7}
$$

The norm of the original actual row, rather than the number of its decorations, is used in (7). This is a canonical-domain construction from actual coefficients. It is not a division of a bare fast map by a branch factor.

## One actual later operation

Let $G_j=\mathcal A_jV_j$ be the unchanged next child operation. In one exterior branch $\ell$, write its scalar branch multiplier as $s_\ell$, its original bare extraction as $\Gamma_\ell$, and its output scalar row as $a^+_\nu$. Core branches and operations outside the marked ancestor contribute zero to the defect. Suppressing the stage index, the relevant local row is

$$
(D_{\alpha,\nu}v)_\ell
=\Gamma_\ell h_{\alpha,\nu}s_\ell v
-h^+_{\alpha,\nu}\Gamma_\ell s_\ell v.
\tag{8}
$$

Scalar factors commute with $h_{\alpha,\nu}$. The exact telescoping identity for the defect in (26) of the preceding transport note is the sum of the rows (8), propagated by their actual remaining suffixes. All estimates below sum over $\ell$ by the original scalar square-sum budget and over $\nu$ by the original tensor-row budget.

There is a useful replacement estimate that does not ask for a graph norm of $v$:

$$
\boxed{
\|\Omega_{j+1}D(v_j-v_{j,\tau})\|_{\rm rms}
\le P_N\left(
\tau^{1/4}+R^{-3/4}
+\tau^{-1/2}R^{-3/2}
\right)M.
}
\tag{9}
$$

To prove it, the exact synthesis relation is

$$
v_j-v_{j,\tau}
=(1-\beta(p_j/\tau))v_j
-b_\tau(p_j)\sum_\nu a_{j,\nu}e_{j,\nu}.
\tag{10}
$$

The second term has weight three-halves bounded by $P_N\tau^{-1/2}M$, so the weight-one operator bound for $D$ gives its contribution in (9). The first part of (8) applied to the first term of (10) costs $P_N\tau^{1/4}M$, by (5).

For its second part retain both actual kernel arguments. Wherever $p_j(b,t)\le2\tau$, scalar Lipschitz transport gives

$$
\sqrt{p^+(b)}
\le\sqrt{2\tau}+P_N\frac{|t|}{\Omega_{j+1}}.
\tag{11}
$$

Thus (5) on the output bounds its Clifford row by
$P_N\Omega_{j+1}^{-1}[\tau^{1/4}+(|t|/\Omega_{j+1})^{1/2}]$.
The actual Gaussian half moment is
$\||t|^{1/2}J\|\le P_N\Omega_{j+1}^{-1/4}$.
It gives the $R^{-3/4}$ term in (9). This uses the original fixed fast gate and does not compare the two configurations by their radii alone.

## Compression into a scalar derivative

Work in one unchanged later slice, writing $f_\nu(b,t)$ for the pulled-back $a_{j,\nu}$ and $f^0_\nu(b)=a^+_\nu(b)$. The actual synthesis kernel is

$$
\psi(b,t)=\vartheta(b,z)\sigma(b)\zeta(t)\chi(b,t),
\qquad
\delta f_\nu=f_\nu-f^0_\nu,
\qquad
\kappa_\nu(b)=\langle\psi,\delta f_\nu\psi\rangle_f.
\tag{12}
$$

Every original collar, common-band cutoff, fast gate, and common section is present in $\psi$. The later scalar branch $s_\ell$ stays outside this kernel. The common fast section is even and is the same for all sixteen charges.

The exact sliced commutator of the scalar $f$ has the form

$$
i[D_\alpha,f]
=c^s_\alpha(d_bf)
+i[E_\alpha,f]
+\sum_\mu C_{\alpha\mu}\partial_\mu f.
\tag{13}
$$

The fast symbol $i[E_\alpha,f]$ and the missing-momentum coefficients $C_{\alpha\mu}$ are odd in fast fermion parity. Their compression between $\psi$ and itself vanishes, including when multiplied by the scalar $f$ or its first derivative. The slow Clifford action is intertwined by the even section. It follows that

$$
\boxed{
\Gamma_\ell h_{j,\alpha,\nu}\Gamma_\ell^*
-h^+_{\alpha,\nu}\Gamma_\ell\Gamma_\ell^*
=c^s_\alpha(d\kappa_\nu)+r_{\alpha,\nu},
}
\tag{14}
$$

where the exact remainder is

$$
r_{\alpha,\nu}
=-2c^s_\alpha\!\left(
\operatorname{Re}\langle\psi,\delta f_\nu\,d\psi\rangle_f
\right).
\tag{15}
$$

Equation (14) is a weak first-derivative identity. In particular, subtracting $h^+$ before compression need not give $i[D,\delta f]$: the missing-momentum symbol of $f^0$ is still present, but it is fast odd and its compression vanishes. No Hessian of $f$, $f^0$, or an ordered eigenvalue is used.

The original scalar Lipschitz estimate, the section moment, and its first parameter derivative give

$$
\|\delta f\|_{\ell^2(\nu)}\le P_N\frac{|t|}{\Omega_{j+1}},
\quad
\||t|\psi\|_f\le P_N\Omega_{j+1}^{-1/2},
\quad
\|d\psi\|_f\le P_N\Omega_{j+1}^{-1}.
\tag{16}
$$

For the last bound, $d_b\zeta=0$ in the fixed slice; the original collar derivative includes the spectator derivative; and the common-band cutoff and shared phase have the first derivative bounds recorded in the common-band theorem. The real part in (15) removes any pure phase contribution, although no improved phase bound is needed.

Consequently, as multiplication rows on the relevant output support,

$$
\boxed{
\|\Omega_{j+1}^{3/2}\kappa\|_{\ell^2(\nu)}\le P_N,
\qquad
\|\Omega_{j+1}^{5/2}r\|_{\rm rms,\ell^2(\nu)}\le P_N,
\qquad
\|\Omega_{j+1}d\kappa\|_{\ell^2(\nu)}\le P_N.
}
\tag{17}
$$

The last estimate follows from (14), the original weight-one Clifford rows, and the bound for $r$. The scalar $\kappa$ is globally Lipschitz on the actual canonical output. For every nonzero contribution, the selected child lies inside the marked ancestor, so the actual collar gives $B>R_c(z)/4\ge c\delta\Omega_{j+1}$ and keeps both scalar arguments away from that ancestor's origin. The existing collar and common-band zero extensions therefore also supply the multiplier-domain extension. No additional cutoff or changed map is needed.

## Copied discard on the synthesized coefficient

Apply the forced child theorem to $v_{j,\tau}$ from (7), and set

$$
u_\ell=(G_jv_{j,\tau})_\ell,
\qquad
d_\ell=(I-\Gamma_\ell^*\Gamma_\ell)s_\ell v_{j,\tau}.
\tag{18}
$$

The theorem explicitly controls this copied row: it is $d=(I-\mathcal A_j^*\mathcal A_j)V_jv_{j,\tau}$, not only the synthesized global defect $v_{j,\tau}-G_j^*G_jv_{j,\tau}$. Its conclusions give

$$
\begin{aligned}
\|\Omega_j^{3/2}d\|&\le P_N\tau^{-3/4}M,\\
\|u\|&\le\tau^{-1/2}M,\\
T^{(j+1)}_\alpha u&=qu\Gamma_\alpha+g^u_\alpha,
\qquad
\|\Omega_{j+1}g^u\|_{\rm rms}
\le P_N\tau^{-3/4}M.
\end{aligned}
\tag{19}
$$

The last line keeps the pre-existing source and moves the bounded local geometric correction and diagonal into the canonical source, using their actual weight-one bounds.

Insert the exact identity $s_\ell v_{j,\tau}=\Gamma_\ell^*u_\ell+d_\ell$ into (8), and then use (14). One obtains

$$
\boxed{
(D_{\alpha,\nu}v_{j,\tau})_\ell
=c^s_\alpha(d\kappa_{\ell,\nu})u_\ell
+r_{\ell,\alpha,\nu}u_\ell
+(\Gamma_\ell h_{j,\alpha,\nu}
-h^+_{\alpha,\nu}\Gamma_\ell)d_\ell.
}
\tag{20}
$$

The final two terms, denoted by $b_{\alpha,\nu}$, satisfy

$$
\|\Omega_{j+1}^{5/2}b\|_{\rm rms}
\le P_N\tau^{-3/4}M.
\tag{21}
$$

All original fast tails and common-band transition terms are contained in the copied discard. Equations (18)–(21) do not assume that the bare vector $v_j$ has a forced equation.

## A free-dilation charge identity

The following form estimate is the mechanism used for the remaining scalar derivative. Work on an actual terminal canonical product, let $F$ be its original descendant-free dilation, and suppose

$$
T_\alpha\eta=q\eta\Gamma_\alpha+g_\alpha,
\qquad
W_\alpha=i(T_\alpha K-qK\Gamma_\alpha-d_\alpha).
\tag{22}
$$

Assume $\Omega W,\Omega d\in L^2$, $\Omega K$ belongs to the complete canonical charge domain, and $\eta$ belongs to that domain without a positive weight. Then

$$
\boxed{
\begin{aligned}
\left|\frac1{16}\sum_\alpha
\operatorname{Re}\langle W_\alpha\Gamma_\alpha,F\eta\rangle\right|
\le{}&\|K\|\,\|[T_\alpha,F]\eta\|_{\rm rms}
+\|FK\|\,\|g\|_{\rm rms}\\
&+\|\Omega d\|_{\rm rms}\,
\|\Omega^{-1}F\eta\|.
\end{aligned}
}
\tag{23}
$$

The pairing on the left uses weights one and minus one. On compact physical cores, move $T_\alpha$ in its first term across the pairing and use

$$
T_\alpha F\eta
=qF\eta\Gamma_\alpha+Fg_\alpha+[T_\alpha,F]\eta.
\tag{24}
$$

The two $q$ terms cancel exactly. Move $F$ in the source term onto $K$, giving (23). Thus $Fg$ is only a distribution in the intermediate identity; no derivative of $g$ is required.

For the domain statement, the complete canonical graded energy decomposition gives control of every free derivative of $\Omega K$. Since $|z_{\rm desc}|\le\Omega$,

$$
\|FK\|
\le C\left(
\|T_\alpha(\Omega K)\|_{\rm rms}+N\|K\|
\right).
\tag{25}
$$

Also $[T_\alpha,F]=-iT_{\alpha,\rm desc\,free}$, up to the fixed sign convention for dilation, and hence
$\|[T_\alpha,F]\eta\|_{\rm rms}\le E_{\rm free}[\eta]^{1/2}$.
Approximate $\Omega K$ in the complete canonical graph and $\eta$ in its unweighted canonical graph, first using physical radial truncation. Then $FK$ converges in $L^2$, while $\Omega^{-1}F\eta$ converges in $L^2$. This proves (23) by closure. It does not ask for an interacting ordinary-gradient estimate.

## Propagation of the small scalar

Let $H$ be the actual remaining suffix after the operation in (20), retaining all of its actual output labels. Define

$$
K_\nu=H(\kappa_\nu u),
\qquad
W_{\alpha,\nu}=Hc_\alpha(d\kappa_\nu)u,
\qquad
E_{H,\alpha}=T'_\alpha H-HT^{(j+1)}_\alpha.
\tag{26}
$$

The all-form suffix theorem and its retained correction give the canonical estimate

$$
\|\Omega E_Hv\|_{\rm rms}
\le P_N\left(R^{-1/2}E_{\rm can}[v]^{1/2}+\|v\|\right).
\tag{27}
$$

Indeed, the corrected intertwiner has weight three-halves, while passing to the canonical charge adds the actual correction with a weight-one multiplication/operator bound. This use of (27) is on the canonical vectors $\kappa_\nu u$, not on an unrestricted bare first extraction.

By (17) and (19), the scalar product rule gives

$$
\|\kappa u\|\le P_N\tau^{-1/2}R^{-3/2}M,
\qquad
E_{\rm can}[\kappa u]^{1/2}
\le P_N\tau^{-3/4}R^{-1}M.
\tag{28}
$$

Set

$$
d_{\alpha,\nu}=H(\kappa_\nu g^u_\alpha)
+E_{H,\alpha}(\kappa_\nu u).
\tag{29}
$$

Weighted analysis contractivity and (27)–(28) show

$$
\|\Omega d\|_{\rm rms}
\le P_N\tau^{-3/4}R^{-3/2}M.
\tag{30}
$$

The exact product rule now has the form needed in (22):

$$
\boxed{
W_{\alpha,\nu}
=i(T'_\alpha K_\nu-qK_\nu\Gamma_\alpha-d_{\alpha,\nu}).
}
\tag{31}
$$

In addition,

$$
\begin{aligned}
\|\Omega^{3/2}K\|&\le P_N\tau^{-1/2}M,\\
\|\Omega W\|_{\rm rms}&\le P_N\tau^{-1/2}M,\\
\|\Omega T'K\|_{\rm rms}+\|FK\|
&\le P_N\tau^{-3/4}M.
\end{aligned}
\tag{32}
$$

The first two lines use (17) and weighted analysis. The third follows from (30)–(31), the bounded massive-band upper value of $q$, and (25). To justify the positive weight in that line, truncate $\Omega$ by bounded radial multipliers in the charge product rule. The bounds for $\Omega K$ and $\Omega T'K$ and the bounded derivative of $\Omega$ put $\Omega K$ in the canonical charge domain by closure.

The terminal second slot remains the original $\eta_{c\nu}$ from the angular current, with its original $F_c$. It is not replaced by $Hu$, and its canonical source is the actual one. In particular,

$$
\|g^\eta\|_{\rm rms}\le P_NR^{-1}M,
\qquad
E_{\rm free}[\eta]^{1/2}
+\|\Omega^{-1}F\eta\|
\le P_N(q+N/R)M.
\tag{33}
$$

Apply (23) to (31) with this second slot. Equations (30), (32), and (33) prove

$$
\left|\frac{2q}{16}\sum_{\alpha,c,\nu,\ell}
\operatorname{Re}\langle W_{\alpha,\nu}\Gamma_\alpha,F_c\eta_{c\nu}\rangle\right|
\le P_Nq\tau^{-3/4}
\left[R^{-1}+R^{-3/2}(q+N/R)\right]M^2.
\tag{34}
$$

This is the required current estimate for the scalar derivative. The compatibility used is only that every $K_\nu$ has the same actual canonical output component as its paired $\eta_{c\nu}$ and that all right Clifford actions are the original common actions.

## Assembly and remaining first-cut current

Telescope the actual local defects (8), propagate (9) and (21) with their actual remaining suffixes, and use (34) for every derivative term. There are at most $N$ operations along an actual path; their sum only enlarges $P_N$. The result before simplifying the floor is

$$
\begin{aligned}
|\mathcal J_{{\rm Cl},k}|
\le P_Nq\Bigl\{&
(q+N/R)\left[
\tau^{1/4}+R^{-3/4}
+\tau^{-3/4}R^{-3/2}
\right]
+\tau^{-3/4}R^{-1}
\Bigr\}M^2.
\end{aligned}
\tag{35}
$$

For $R\ge\tau^{-2/3}$, both $R^{-3/4}$ and $\tau^{-3/4}R^{-3/2}$ are at most a constant times $\tau^{1/4}$. Since $0<\tau<1$, the remaining mixed terms are bounded by $P_Nq/(\tau R)$. This proves (1), and insertion into the preceding transport theorem proves (2).

The improvement is at the level of the actual current. At a crossing of two original-axis eigenvalues inside a later extracted block, Gaussian averaging can change the slow gradient of an angular scalar by order $\Omega^{-1}$ on a layer of width $\Omega^{-1/2}$. This is consistent with (17): the scalar discrepancy has size $\Omega^{-3/2}$ while its derivative need not gain a radius power. The charge identity (23) is what uses the smaller scalar amplitude.

The remaining term is therefore precisely

$$
\mathcal J_{{\rm cut},k}(\tau)
=\frac q{16}\sum_{\alpha,c}
\operatorname{Re}
\left\langle
c_\alpha(dp_c)\xi_{c,\tau}\Gamma_\alpha,
F_c\xi_{c,\tau}
\right\rangle,
\qquad
dp_c=d_{\rm stop}p_c+d_{\rm desc\,free}p_c,
\tag{36}
$$

with the original canonical synthesis, forcing, and stopped-energy comparison of the preceding note. Its cross-cut collision compatibility and its reduction to favorable stopped energy remain separate obligations. No replacement partition, arbitrary common product, or changed fast map has entered (1)–(36).

## Bare-row continuation

The forty-sixth-batch [transport theorem](stopped-resonant-transport.md) supplies the canonical graph of the original collared bare row. The forced-child discard bound and full suffix corrector therefore apply directly, without low-cut synthesis in the later-Clifford chain. The resulting correction has weight $3/2$ and its new source remainder has weight $5/2$ for every charge. This does not remove other uses of spectral synthesis or close first-cut and diagonal/interterminal transport.
