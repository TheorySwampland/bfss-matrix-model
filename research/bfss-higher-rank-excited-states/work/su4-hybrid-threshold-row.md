# SU(4) hybrid threshold row

Date: 2026-10-16. Batch: 050. Status: a constructed coarse coefficient whose bulk and radial refinement source have the outer $5/2$ weight uniformly across an arbitrarily deep inner-to-outer scale ratio. The exact $H_3$ is retained in the deep region. The construction uses the actual local corrected charge lift and keeps every lateral collision source explicitly. It does not yet close the global family of collision interfaces or prove an SU(4) first-moment theorem. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

## Operator and scale

Use one normalized physical supercharge and write

$$
K_o=H_3+T_y=S_o^2,
\qquad K_f=H_2+T_x+T_y=S_f^2,
\qquad r=\langle y\rangle,
\qquad L\asymp |x|.
\tag{1}
$$

The internal operators and Clifford spaces are complete. In particular, $H_3$ is the original physical child operator, and $H_2$ in the fine row is not replaced by a point-band projection. Let $T$ be the actual inner $2+1$ vacuum embedding from the fine row into the $H_3$ factor, tensored with the identity in $y$.

Fix an actual parent eigenvector of energy $0<E\le M$. It is enough to work with a component satisfying $Q_4\psi=q\psi$, where $q=\pm\sqrt E$ for this fixed supercharge. The two corresponding projections are contractions on the energy eigenspace, so this decomposition costs no inverse power of $E$ in any estimate. Equivalently one may keep the complete two-column charge orbit throughout.

Let $f_o$ and $f_f$ be the actual coarse and direct fine extractions, with padded physical cutoffs. Their equations are

$$
(S_o-q)f_o=b_o+n_o,
\qquad
(S_f-q)f_f=b_f+n_f.
\tag{2}
$$

Here $b_j$ denotes the complete bulk charge source and $n_j$ every ordinary slow cutoff source. Coercive fast-boundary and potential-gate terms can be included in $b_j$, using the physical transverse localization before extraction. The [actual bulk estimate](fixed-rank-bulk-threshold-source.md) and the reference form comparison give

$$
\|r^{5/2}b_o\|\le C_M\|\psi\|,
\qquad
\|\rho_f^{5/2}b_f\|\le C_M\|\psi\|,
\qquad
\|f_f\|_{\mathcal V_f}\le C_M\|\psi\|,
\tag{3}
$$

where $\rho_f=\langle(x,y)\rangle$ on the fixed fine cone. These statements retain the full child graph. They do not assign an outer weight to an inner source of size $L^{-5/2}$ in the region $L\ll r$.

## Corrected extension

The [local coarse charge lift](su4-local-coarse-charge-lift.md) supplies maps

$$
T_{q,L}=T+Z_{q,L}
\tag{4}
$$

for inputs supported in an inner annulus $|x|\asymp L$, the separated relative child cone, and a spectator ball $|y|\le CL$. Their outputs have compact padded support with $|x|\asymp L$ and $|y|\le C'L$. Uniformly for real $|q|\le\sqrt M$,

$$
\begin{aligned}
\|Z_{q,L}v\|_{\mathcal V_o}&\le C_ML^{-1}\|v\|_{\mathcal V_f},\\
\|Z_{q,L}v\|&\le C_ML^{-3/2}\|v\|_{\mathcal V_f},\\
\|(S_o-q)T_{q,L}v-T(S_f-q)v\|
&\le C_ML^{-5/2}\|v\|_{\mathcal V_f}.
\end{aligned}
\tag{5}
$$

The right side of the last difference contains the uncorrected $T$. The local construction uses a minimal-domain closed-range inverse and controls its cokernel; it does not assume self-adjointness of a charge compressed to a Dirichlet chart.

Consider inputs $v$ supported in

$$
\mathcal E_c=\{L\ge cr\}
\tag{6}
$$

inside the selected fine cone, for one fixed $c>0$. Choose a real squared dyadic partition only in the inner scale,

$$
\sum_j\beta_j(x)^2=1,
\qquad \operatorname{supp}\beta_j\subset\{|x|\asymp L_j\},
\qquad |d\beta_j|\le C/L_j.
\tag{7}
$$

No separate partition in the potentially much smaller outer scale is needed. On the support of $\beta_jv$, (6) gives $|y|\le C_cL_j$, exactly the spectator support allowed in (5). Define

$$
\mathcal L_qv
=\sum_j\beta_jT_{q,L_j}(\beta_jv)
=Tv+\sum_j\beta_jZ_{q,L_j}(\beta_jv).
\tag{8}
$$

The multipliers on the coarse space are the same inner slow-coordinate multipliers on the support of $T$ and each local correction. They may be extended smoothly to the rest of that space. All outputs have finite overlap in the inner scale. Thus (8) defines a map into the genuine coarse charge domain, using (5) and the complete fine form norm.

Let $\mathcal E_{q,j}=(S_o-q)T_{q,L_j}-T(S_f-q)$. The exact product rule yields

$$
\begin{aligned}
\mathcal E_qv
&:=(S_o-q)\mathcal L_qv-T(S_f-q)v\\
&=\sum_j\beta_j\mathcal E_{q,j}(\beta_jv)
+\sum_j[S_o,\beta_j]Z_{q,L_j}(\beta_jv).
\end{aligned}
\tag{9}
$$

There are no omitted principal partition terms. They vanish separately:

$$
\sum_j\beta_jT[S_f,\beta_j]=0,
\qquad
\sum_j[S_o,\beta_j]T\beta_j=0,
\tag{10}
$$

by $T\beta_j=\beta_jT$ and $\sum_j\beta_j^2=1$. In particular no intertwining assumption is used to cancel (10).

On every output in (9), $r\le C'L_j$. The first term in (9) has size $L_j^{-5/2}$ by (5); the second has size $L_j^{-1}L_j^{-3/2}$. Finite overlap and the ordinary fine IMS estimate therefore give the concrete extension bound

$$
\boxed{
\|r^{5/2}\mathcal E_qv\|^2
\le C_M\sum_j\|\beta_jv\|_{\mathcal V_f}^2
\le C_M\|v\|_{\mathcal V_f}^2.
}
\tag{11}
$$

This estimate is uniform as $L/r\to\infty$. The padded correction can spread the outer coordinate by $O(L_j)$, but this causes no loss: its whole support still has $r\lesssim L_j$, and overlap is counted in $x$, not in a second outer dyadic index.

The abstract extension (8) does not require the physical outer $3+1$ chart to remain valid. Only the inner $2+1$ chart in the $H_3$ factor is used there. This distinction permits the extension to continue after an external root of the original coarse physical chart has become small.

## Shared radial interface

Choose a fixed selected fine patch on the comparable collar $L\asymp r$, with all relevant fine gaps bounded below by a fixed multiple of $r$. Let $t=t(L/r)$ be zero for $L\le c_0r$ and one for $L\ge c_1r$, where $0<c_0<c_1$ are fixed within the padded coarse/fine overlap. Let $\eta$ be a smooth lateral cutoff supported in this selected patch and put

$$
\kappa_f=\eta_ft_f,\qquad \kappa_o=\eta_ot_o.
\tag{12}
$$

The coarse multipliers are chosen to agree with the same slow-coordinate functions on the entire compact fast support of $T$. Hence

$$
\kappa_oT=T\kappa_f,\qquad t_oT=Tt_f,
\qquad \eta_oT=T\eta_f.
\tag{13}
$$

Such functions extend smoothly to the complete coarse child space. They can be taken constant on that fast support and cut off only in a padded fast collar. The additional fast-collar source is coercive and is already included in (3). On the radial transition, $|dt|\le C/r$; the derivatives of $\eta$ are left in the lateral source below. No fine projection is applied in the deep region.

Fix the pre-existing extraction cutoffs in this order. On the selected patch where $\eta=1$, place the coarse extraction's outer radial cutoff entirely where $t=1$, while keeping it inside the padded physical coarse chart. Place the fine extraction's inner radial cutoff entirely where $t=0$. For a fixed inner $L$-cutoff this is achieved by first choosing that cutoff and then increasing the outer interface radius. Consequently every noncompact coarse radial cutoff source in $n_o$ on this patch is multiplied by $1-\kappa_o=0$, and every fine inner radial cutoff source in $n_f$ is multiplied by $\kappa_f=0$. A fixed compact remainder is included in (3). Thus (20) below does not retain the original radial source under a new name: the surviving cutoff terms from these choices are confined to the lateral transition of $\eta$.

The two physical extractions use the same cutoff on the radial transition. The [actual refinement comparison](su4-refinement-neck-current.md), including its inner complementary reconstruction, gives there

$$
f_o=T f_n+g_{\rm in},
\qquad
\|f_n-f_f\|+\|g_{\rm in}\|
\le C_Mr^{-3/2}n_r.
\tag{14}
$$

The neighboring annular masses satisfy $\sum_r n_r^2\le C_M\|\psi\|^2$. Thus

$$
\|f_o-Tf_f\|\le C_Mr^{-3/2}n_r
\tag{15}
$$

on this collar. This is an estimate for the actual eigenstate, not an arbitrary small coordinate pullback in the full form norm.

One also needs the principal-symbol comparison, rather than only the retained charge comparison. In the inner normal chart the slow Clifford symbol differs from its product value by $O(|z|/L)$. The half-density and spin zero-order terms do not contribute to a scalar commutator. The frozen Gaussian moment $\||z|\chi\|\le CL^{-1/2}$ consequently gives

$$
\|([S_o,t_o]T-T[S_f,t_f])v\|
\le C r^{-1}L^{-3/2}\|v\|
\le Cr^{-5/2}\|v\|
\tag{16}
$$

on $\operatorname{supp}dt$, where $L\asymp r$. This estimate concerns a bounded Clifford multiplier and needs no separate unbounded child momentum estimate.

## Hybrid equation

Define the concrete coarse-space coefficient

$$
\boxed{
u_o=(1-\kappa_o)f_o+\mathcal L_q(\kappa_f f_f).
}
\tag{17}
$$

The input to $\mathcal L_q$ lies in (6). Compact padded support of the corrections implies that $u_o=f_o$ in a sufficiently deep cone $L/r<c_*$, for one fixed $c_*>0$. In particular its operator in that region is exactly $S_o$ with the complete $H_3$ child. No inner $L^{-5/2}$ error has been introduced there.

The exact charge equation is

$$
\begin{aligned}
(S_o-q)u_o
={}&(1-\kappa_o)(b_o+n_o)
+T\kappa_f(b_f+n_f)\\
&-[S_o,\kappa_o]f_o
+T[S_f,\kappa_f]f_f
+\mathcal E_q(\kappa_f f_f).
\end{aligned}
\tag{18}
$$

Separate the radial matching term

$$
\begin{aligned}
M_{
\rm rad}
={}&-\eta_o[S_o,t_o](f_o-Tf_f)\\
&-\eta_o\bigl([S_o,t_o]T-T[S_f,t_f]\bigr)f_f
\end{aligned}
\tag{19}
$$

from the complete lateral source

$$
\boxed{
\begin{aligned}
N_{
\rm lat}
={}&(1-\kappa_o)n_o+T\kappa_fn_f\\
&-t_o[S_o,\eta_o]f_o
+Tt_f[S_f,\eta_f]f_f.
\end{aligned}
}
\tag{20}
$$

The formula retains both sides of every remaining ordinary cutoff. Equations (15)–(16) imply

$$
\|M_{{\rm rad},r}\|\le C_Mr^{-5/2}n_r.
\tag{21}
$$

The fine bulk term in (18) is supported where $L\gtrsim r$, so its $r^{5/2}$ norm follows from (3). Multiplication by $\kappa_f$ preserves the fine form graph; its radial derivative is $O(L^{-1})$ on its transition and its lateral derivatives have the same fixed-cone bound. Combining (3), (11), and (18)–(21) proves

$$
\boxed{
\left\|r^{5/2}
\left[(S_o-q)u_o-N_{\rm lat}\right]\right\|
\le C_M\|\psi\|.
}
\tag{22}
$$

This is the new multiscale estimate. It includes the actual bulk term and the radial coarse-to-fine cutoff term. Its constant is independent of the depth $L/r$ of the original nested branch. The deep region uses the exact child dynamics; the inner correction is assembled only where its own decay controls the outer weight.

## Remaining collision source

Equation (22) does not bound $N_{\rm lat}$ by the same weighted norm. It identifies that source exactly after removing the deep inner bulk deficit. In the selected three-center configuration, a different coarse collision occurs only where $L\asymp r$: the other two pair separations are nondegenerate fixed linear combinations of $x$ and $y$, so they are comparable to $L$ when $L\gg r$. Those comparable-scale lateral terms must be matched to the neighboring coarse row using the same physical cutoff and corrected extraction.

A boundary of the relative child cone is different. It can require a further refinement of the SU(2) child and is retained in $n_f$. On a fixed finite SU(2) point band the established point-state moment estimate supplies the extra cutoff gain, but projecting onto that band before applying the exact $H_3$ equation would reintroduce an uncontrolled inner commutator. The construction above therefore keeps the complete fine $H_2$ until the terminal-band analysis is performed in its own row.

The outer response or Morawetz estimate may now be applied to the actual hybrid equation (18) once this remaining family of lateral sources is matched or controlled. Its application need not assume an SU(3) inequality of the form $i[H_3,A_3]\ge2H_3$ on its continuum. Such an inequality would fail on an inherited positive child threshold. The present result instead resums the inner dynamics by retaining $H_3$ in (1), and proves the precise weighted radial-interface estimate needed for that approach.

No global collision-source cancellation, full SU(4) first moment, or positive-point finiteness conclusion is inferred from (22) alone.
