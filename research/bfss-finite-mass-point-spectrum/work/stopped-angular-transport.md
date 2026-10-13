# Actual transport of the angular row

The fortieth-batch [later Clifford-current theorem](stopped-clifford-transport.md) controls the retained current $\mathcal J_{{\rm Cl},k}$ below by the same perturbative error as the remainder. The proof uses actual intermediate synthesis, copied discard, compression to a small scalar derivative and charge integration. The genuine grouped first-cut current, including its stopped/free split and collision compatibility, remains unresolved.

## Result and scope

The original angular current has an actual grouped canonical representation, with one later Clifford transport current retained explicitly. The first fast extraction transports the original angular Clifford row with a five-halves radius weight. Its scalar row has the stronger weight three. These estimates do not differentiate eigenprojections: the chosen-axis matrix is unchanged when this first fast coordinate is removed.

The scalar angular row then passes through the entire actual suffix with weight three-halves. A bounded reconstruction from the original terminal coefficients gives a common canonical coefficient within each fixed cut and identical suffix. This comparison holds in the free derivative graph and uses only first derivatives of the original scalar factors. It does not assign a graph estimate to an unrestricted bare fast map.

For $0<\tau<1/4$, the resulting identity is

$$
\boxed{
\mathcal J_{{\rm ang},k}
=\mathcal J_{{\rm cut},k}(\tau)
+\mathcal J_{{\rm Cl},k}
+\mathcal R_{k,N}(\tau,R),
\qquad
|\mathcal R_{k,N}(\tau,R)|
\le P_N\left(\tau^{1/4}q^2+\frac q{\tau R}\right)M^2.
}
\tag{1}
$$

Here $\mathcal J_{{\rm cut},k}(\tau)$ is the first-cut scalar current in (31), on the canonically forced coefficient constructed below. The actual later-suffix Clifford current $\mathcal J_{{\rm Cl},k}$ is defined in (28). Neither retained term is asserted small or favorable. Both the stopped and descendant-free components of the grouped angular gradient remain present.

Throughout, $P_N$ denotes an enlarged polynomial in $N$ and $\delta^{-1}$, with fixed-profile and massive-band constants allowed. The existing polynomial floors, $R^2\ge C N$, and $R\ge\tau^{-2/3}$ are imposed. Thus the error in (1), also after the finite insertion sum, is perturbative by choosing a polynomially small $\tau$ and a larger polynomial floor. This statement does not include the retained Clifford current.

This is a thirty-ninth-batch derivation. The entry was reread in full. The inputs are [the actual angular-domain theorem](stopped-angular-domain.md), [the original first-cut grouping](stopped-angular-factor.md), the actual maps in [the ancestor-adapted frame](ancestor-adapted-frame.md) and [the adaptive forest](adaptive-forest-frame.md), and the fast moments in [the actual radial transport](stopped-fast-transport.md). Only this new note is changed. No preceding unchanged proof is independently reviewed here.

## Original label identification

Fix one actual insertion and write $w=\rho u$, where $u$ is its actual prefix coefficient. Let $c=(e,h)$ specify its original selected axis and first noncollision boundary. Write $\nu$ for the unchanged dyadic decorations with this first boundary, and set

$$
a_{c\nu}(x)
=\omega_e(x)\prod_{i=1}^{n-1}u_{m_i}(g_{e,i}(x)/s(x)),
\qquad s=r/(16n^{3/2}),
\tag{2}
$$

where $m_i=0$ for $i<h$ and $m_h\ge1$. All later $m_i$ are retained.

After the boundary is chosen, the actual binary chart, its fast variable, the ordered child ranks, the common fast section and phase, and the fixed fast gate depend on $c$, not on $\nu$. The original auxiliary collar is the fixed function of $B/R_c$ and $n^{3/2}g_h/B$ from the ancestor-adapted construction; it likewise does not use a dyadic decoration. The later deterministic stopping operation uses the current ranks and coordinates. Consequently, under the identification of identical canonical copies, the actual maps are

$$
\Gamma_{c\nu}=\Gamma_c,
\qquad H_{c\nu}=H_c,
\qquad P_{c\nu}=H_c\Gamma_c.
\tag{3}
$$

The output of $H_c$ still has its entire actual suffix label. Equation (3) identifies only duplicate copies with the same cut and the same subsequent choices. It does not identify products belonging to different cuts or different suffix choices. All original $\nu$ labels remain in the sums.

The actual terminal row and its angular insertion are therefore

$$
\eta_{c\nu}=H_c\Gamma_c a_{c\nu}w,
\qquad
\lambda_{\alpha,c\nu}
=-iH_c\Gamma_c c_\alpha(da_{c\nu})w.
\tag{4}
$$

The descendant-free dilation $F_c$ and complete terminal canonical charge $T'_{\alpha,c}$ are identical across these duplicate $\nu$ copies. They retain their dependence on the actual suffix label.

## First extraction without a collision derivative

In the original $c=(e,h)$ chart, write $x=b+t$. The gauge slice has

$$
t_e=0,\qquad X_e=b_e,\qquad
Q_i:=\|X_i\|^2=\|b_i\|^2+\|t_i\|^2,
\qquad r^2=B^2+|t|^2.
\tag{5}
$$

Removing $t$ leaves $X_e$, every ordered eigenvalue gap of $X_e$, and every spectral projector occurring in its first derivative unchanged. It changes the original factors only through the nine squared norms $Q_i$, including the scale $s$ in their gap ratios and the axis weights. In particular, the numerical ratio $g_i/s$ changes only through its denominator; its numerator is exactly unchanged.

For this calculation regard the original scalar row as $A_\nu(g,Q)$. The scalar dyadic profile bounds and tensor-product rule give, on a radius-comparable interval,

$$
\begin{aligned}
\|(\partial_g A_\nu)_\nu\|&\le P_N/r,&
\|(\partial_Q A_\nu)_\nu\|&\le P_N/r^2,\\
\|(\partial_Q\partial_g A_\nu)_\nu\|&\le P_N/r^3,&
\|(\partial_Q^2 A_\nu)_\nu\|&\le P_N/r^4.
\end{aligned}
\tag{6}
$$

The norms include the displayed finite derivative indices and all original decorations in this fixed-cut group. These are derivatives in independent scalar variables. They use the bounds for $u_m'$, $u_m''$, $t u_m'$, and $t^2u_m''$ and do not contain an inverse eigenvalue gap. The axis weight is a smooth function of $Q/r^2$ on its support. Its extension near a vanishing $Q_i$ is harmless because the corresponding axis profile is flat there.

Define the output scalar and Clifford rows at this first extraction by

$$
a^0_{c\nu}(b)=a_{c\nu}(b),
\qquad h^0_{\alpha,c\nu}=c^{\rm slow}_\alpha(d_ba^0_{c\nu}).
\tag{7}
$$

The physical covector in the chart has the exact decomposition

$$
c_\alpha(da_{c\nu})_{\rm chart}
=\sum_i(\partial_{g_i}A_\nu)c_\alpha(dg_i)
+2\sum_i(\partial_{Q_i}A_\nu)
\bigl(c^{\rm slow}_\alpha(b_i)+c^{\rm fast}_\alpha(t_i)\bigr).
\tag{8}
$$

Every $dg_i$ belongs to the block-diagonal chosen-axis direction. Thus its Clifford multiplier is slow. Formula (8) is an equivariant multiplication identity; it does not differentiate the chart map. At a simple-spectrum point, (5)--(6) give

$$
\begin{aligned}
\|(a_{c\nu}(b,t)-a^0_{c\nu}(b))_\nu\|
&\le P_N\frac{|t|^2}{B^2},\\
\|(c_\alpha(da_{c\nu})_{\rm chart}-h^0_{\alpha,c\nu})_\nu\|
&\le P_N\left(\frac{|t|}{B^2}+\frac{|t|^2}{B^3}\right).
\end{aligned}
\tag{9}
$$

The same almost-everywhere bounds hold through internal collisions because the eigenprojection in (8) is the same on its two sides and has bounded norm. No Hessian of an ordered eigenvalue is taken.

The even common section intertwines slow Clifford multiplication. The actual Gaussian moments are $\||t|J\|\le P_NB^{-1/2}$ and $\||t|^2J\|\le P_NB^{-1}$. The original collar and moving floor give $B\ge c\delta\Omega_0$. Applying the actual fiber contraction to (9), keeping its gate and collar, proves the operator-row bounds

$$
\boxed{
\begin{aligned}
\|\Omega_0^3(\Gamma_ca_{c\nu}-a^0_{c\nu}\Gamma_c)_\nu\|
&\le P_N,\\
\|\Omega_0^{5/2}
(\Gamma_cc_\alpha(da_{c\nu})-h^0_{\alpha,c\nu}\Gamma_c)_\nu\|
&\le P_N.
\end{aligned}
}
\tag{10}
$$

Summing the at most $9(n-1)$ fixed cuts changes only $P_N$. Within each cut the tensor-row estimates, rather than a count of dyadic decorations, are used. Equation (10) is a bounded multiplication/analysis estimate. No bare-map canonical graph estimate is inferred from it.

## Scalar transport through the actual suffix

There is a canonical way to evaluate the original scalar on every later product in this fixed-cut suffix. Embed the surviving marked blocks and their released centers into the original marked ancestor, setting every already removed fast variable to zero. In any fixed ordered block identification this embedding $E_j$ is linear and isometric. A subsequent change of basis inside a selected child is an embedded ancestor gauge transformation, so the original gauge-invariant scalar has the same value in either representative.

Let

$$
a^j_{c\nu}=a_{c\nu}\circ E_j.
\tag{11}
$$

These remain the original scalar functions evaluated on the surviving coordinates. They are gauge invariant under every current child gauge group. A split outside the marked ancestor leaves them unchanged. For a split inside it, the old and new representatives can be aligned by the actual child gauge transformation, and their difference is precisely that split's fast coordinate $t_j$.

The total squared marked-radius loss is at most $4N$. On the image of $w=\rho u$, the original marked radius is at least its moving floor. Therefore, at the stated floor, the marked radius along every such interpolation is at least $c\delta\Omega_j$. The original row Lipschitz estimate then gives

$$
\|(a^j_{c\nu}(b,t)-a^{j+1}_{c\nu}(b))_\nu\|
\le P_N\frac{|t|}{\Omega_j}.
\tag{12}
$$

The later scalar branch factors commute with this row. Its contraction against the actual Gaussian gains $\Omega_j^{-1/2}$ by the first fast moment. Telescoping through the actual suffix and using weighted analysis contractivity therefore proves

$$
\boxed{
\left\|\Omega^{3/2}
\bigl(H_ca^0_{c\nu}-a^f_{c\nu}H_c\bigr)_\nu
\Gamma_cw\right\|_{\ell^2(c,\nu)}
\le P_NM.
}
\tag{13}
$$

Every actual later core choice is included; it removes no coordinate and contributes zero to this scalar difference. The proof is a scalar Lipschitz argument across aligned physical kernel arguments. It is not based merely on a comparison of their radii.

Put

$$
\xi_c=H_c\Gamma_cw,
\qquad
e_{c\nu}=\eta_{c\nu}-a^f_{c\nu}\xi_c.
\tag{14}
$$

Combining (10) and (13) gives

$$
\|\Omega^{3/2}e\|\le P_NM,
\qquad
\|\xi\|_{\ell^2(c)}\le\sqrt{9(n-1)}M.
\tag{15}
$$

Only the Hilbert norm of $\xi$ is used. In particular, it is not assumed to satisfy a canonically forced equation.

## Small grouped weight

Suppress $c$ temporarily. The unchanged fixed-cut row has tensor form

$$
(a_\nu)_\nu
=\omega_e\left(\prod_{i<h}u_0(t_i)\right)
W(t_h)\otimes\bigotimes_{i>h}U(t_i),
\quad t_i=g_i/s,
\quad U=(u_m)_{m\ge0},\quad W=(u_m)_{m\ge1}.
\tag{16}
$$

Consequently

$$
p:=\sum_\nu a_\nu^2
=\omega_e^2\prod_{i<h}u_0(t_i)^2(1-u_0(t_h)^2).
\tag{17}
$$

The nonnegative scalar profiles obey Glaeser estimates

$$
|d\omega_e|^2\le Cr^{-2}\omega_e,
\qquad |u_0'|^2\le Cu_0,
\qquad
\|W'(t)\|^2\le C\max(1,t)^{-2}\|W(t)\|.
$$

For $1<t<2$, $W$ has only its first nonzero component; for $t\ge2$, its norm is one and the usual dyadic derivative estimate applies. Since $|dt_i|^2\le Cn^3r^{-2}\max(1,t_i)^2$, a finite tensor-product Leibniz estimate gives

$$
\boxed{
\sum_\nu|da_\nu|^2\le\frac{Cn^5}{r^2}\sqrt p,
\qquad
|dp|\le\frac{Cn^{5/2}}r p^{3/4}.
}
\tag{18}
$$

In each differentiated factor, all the other factor norms are at most one; their product times the square root of the differentiated factor's squared norm is at most $\sqrt p$. This proves (18) without a label count. Restriction to each isometric embedding (11) preserves these estimates. On the actual output support, $r\ge c\delta\Omega$.

## Canonical reconstruction from the actual row

Write $a_\nu=a^f_{c\nu}$ and $p_c=\sum_\nu a_\nu^2$ in each actual output component. Choose a fixed smooth $\beta$ equal to zero on $[0,1]$ and one on $[2,\infty)$, and define

$$
b_\tau(p)=\begin{cases}\beta(p/\tau)/p,&p>0,\\0,&p=0,\end{cases}
\qquad
\zeta_c=\sum_\nu a_\nu\eta_{c\nu},
\qquad
\xi_{c,\tau}=b_\tau(p_c)\zeta_c.
\tag{19}
$$

The coefficient multiplier is identically zero near $p=0$ and bounded everywhere. This construction synthesizes only duplicate canonical copies in (3). It does not divide the actual coefficient by an individual angular factor.

The row $b_\tau(p)a$ has norm at most $\tau^{-1/2}$. Equation (18) also gives

$$
\left(\sum_\nu|d(b_\tau(p)a_\nu)|^2\right)^{1/2}
\le \frac{P_N}{\Omega}\tau^{-3/4}.
\tag{20}
$$

Indeed, the two differentiated terms have sizes bounded by $p^{-1}p^{1/4}$ and $p^{-2}p^{3/4}p^{1/2}$ on $p\ge\tau$. The transition derivative of $\beta$ has the same bound.

The actual terminal sources satisfy

$$
T'_{\alpha,c}\eta_{c\nu}
=q\eta_{c\nu}\Gamma_\alpha+g_{\alpha,c\nu},
\qquad \|g\|_{\rm rms}\le P_NR^{-1}M.
\tag{21}
$$

Applying the complete charge product rule directly to (19)--(21) proves

$$
\boxed{
\begin{aligned}
\|\xi_\tau\|&\le\tau^{-1/2}M,\\
T'_{\alpha,c}\xi_{c,\tau}
&=q\xi_{c,\tau}\Gamma_\alpha+g_{\tau,\alpha,c},
&\|g_\tau\|_{\rm rms}&\le P_N\tau^{-3/4}R^{-1}M.
\end{aligned}
}
\tag{22}
$$

The same product rule for the stopped charge alone gives the actual energy comparison

$$
\boxed{
E_{\rm stop}[\xi_\tau]
\le 2\tau^{-1}E_{\rm stop}[(\eta_{c\nu})]
+P_N\tau^{-3/2}R^{-2}M^2.
}
\tag{23}
$$

No ordinary interacting gradient is estimated in these statements. Bounded scalar synthesis and its first derivative give graph inclusion by closure from finite physical cores. All coefficients vanish on the actual support near the marked origin; a smooth extension there may be used in this domain argument without altering the actual vectors.

Define the common-output mismatch $z_{c\nu}=\eta_{c\nu}-a_\nu\xi_{c,\tau}$. From (14), (19), and $b_\tau p=\beta$,

$$
z=(1-\beta)a\xi+(I-b_\tau aa^*)e.
$$

The second parenthesis is a contraction and $\|(1-\beta)a\|\le\sqrt{2\tau}$. Equations (15) and (22) consequently give

$$
\boxed{
\begin{aligned}
\|z\|&\le P_N(\sqrt\tau+R^{-3/2})M,\\
\|T'z\|_{\rm rms}
&\le P_N\left[q(\sqrt\tau+R^{-3/2})
+\tau^{-3/4}R^{-1}\right]M,\\
\|D_{\rm free}z\|&\le\|T'z\|_{\rm rms}.
\end{aligned}
}
\tag{24}
$$

The second line follows from the exact forced equation for $z$ and the scalar commutator with $a_\nu$; its derivative term is bounded by (18)--(20). The last line is the canonical graded energy decomposition with all interacting factors retained.

There is a matching first-slot comparison. Put $h^f_{\alpha,c\nu}=c_\alpha(da^f_{c\nu})$. Since $\xi_\tau=\beta\xi+b_\tau\sum a_\nu e_\nu$, (15) and the small-$p$ part of (18) imply

$$
\boxed{
\|(\Omega h^f_{\alpha,c\nu}(\xi_c-\xi_{c,\tau}))_{c,\nu}\|
\le P_N\left(\tau^{1/4}+\tau^{-1}R^{-3/2}\right)M.
}
\tag{25}
$$

This estimate uses no derivative of the error in (15).

## Exact current decomposition

Define the later-suffix Clifford defect on the actual initial-cut coefficient by

$$
\Delta_{\alpha,c\nu}
=H_ch^0_{\alpha,c\nu}\Gamma_cw
-h^f_{\alpha,c\nu}\xi_c.
\tag{26}
$$

It is a well-defined weighted Hilbert row. The first-derivative budget and weighted analysis contractivity give

$$
\|\Omega\Delta\|_{\rm rms}\le P_NM.
\tag{27}
$$

No better weight is claimed. Retain its exact actual current

$$
\boxed{
\mathcal J_{{\rm Cl},k}
=\frac{2q}{16}\sum_{\alpha,c,\nu}
\operatorname{Re}
\langle\Delta_{\alpha,c\nu}\Gamma_\alpha,F_c\eta_{c\nu}\rangle.
}
\tag{28}
$$

The pairing means weights one and minus one. The actual free energy gives $\|\Omega^{-1}F\eta\|\le C(q+N/R)M$, so (28) is finite and has the direct bound $P_Nq(q+N/R)M^2$. Its leading coefficient does not decay with the floor.

Starting from the original primitive angular current, the first-extraction error in (10) contributes at most

$$
P_NqR^{-3/2}(q+N/R)M^2.
\tag{29}
$$

Subtract (28). The remaining first slot is $h^f_{\alpha,c\nu}\xi_c$. Replace it by $h^f_{\alpha,c\nu}\xi_{c,\tau}$ using (25), and replace the second coefficient by $a_\nu\xi_{c,\tau}$ using (24). For the latter step use

$$
\|\Omega^{-1}F_cz\|
\le C\left(\|D_{{\rm free},c}z\|+\frac NR\|z\|\right).
\tag{30}
$$

These estimates prove the remainder budget in (1), after enlargement of $P_N$ on the original massive band. They require no positive radius moment.

The derivative of $a_\nu$ in $F_c(a_\nu\xi_{c,\tau})$ has zero real pairing with $h^f_{\alpha,c\nu}\xi_{c,\tau}\Gamma_\alpha$, since the latter Clifford multiplier times the commuting right action is self-adjoint. The remaining sum uses $\sum_\nu a_\nu da_\nu=\tfrac12dp_c$. Hence the canonical grouped term is exactly

$$
\boxed{
\mathcal J_{{\rm cut},k}(\tau)
=\frac q{16}\sum_{\alpha,c}
\operatorname{Re}
\left\langle c_\alpha(dp_c)\xi_{c,\tau}\Gamma_\alpha,
F_c\xi_{c,\tau}\right\rangle.
}
\tag{31}
$$

The coefficient in (31) is the explicitly constructed actual synthesis (19), with forcing (22) and stopped-energy comparison (23). Its defining pairing needs only first derivatives of $p_c$ and the canonical free graph. No second-derivative regularity of $p_c$ is presumed.

## Retained stopped and free component

In each output label write the marked surviving coordinates as $(y_c,z_c)$, with all stopped internal coordinates in $y_c$ and all released descendant centers in $z_c$. Then

$$
c_\alpha(dp_c)
=c_\alpha(d_{y_c}p_c)+c_\alpha(d_{z_c}p_c).
\tag{32}
$$

Both terms occur in (31). They are not replaced by a stopped projection. The potential-zero factorization in [the preceding algebra note](stopped-angular-factor.md) becomes applicable only after a justified further reduction to its stopped derivative form and control of the resulting cubic multiplier. Equations (22)--(24) now provide an actual canonical coefficient for such a reduction, but do not themselves perform it.

For later extractions, unlike (5), the removed fast coordinate can have a nonzero component in the original selected axis. The ordered eigenprojections of that ancestor matrix can consequently change. Its scalar Lipschitz estimate proves (13); it does not prove a corresponding inverse-radius improvement of (27). Restricting a spectral scalar to a final block-diagonal embedding can also leave crossings between eigenvalues of different retained blocks. A smooth second-derivative multiplier on that product must not be presumed.

The grouped collision residue has an explicit compatibility target. At a fixed axis put $q_i=u_0(g_i/s)^2$ and $Q_{<i}=\prod_{\ell<i}q_\ell$, so that $p_h=\omega_e^2Q_{<h}(1-q_h)$. For any unchanged cut-dependent operator coefficients $A_h$, scalar differentiation gives

$$
\boxed{
\sum_h(\partial_{q_i}p_h)A_h
=\omega_e^2Q_{<i}(\overline A_{>i}-A_i),
\qquad
\overline A_{>i}
=\sum_{h>i}\left(\prod_{i<\ell<h}q_\ell\right)(1-q_h)A_h.
}
\tag{33}
$$

At an internal collision $g_k=0$, the direct factor has $q_k=1$ and $q_k'=0$. The inverse-gap Hessian residue of the weighted cut sum is therefore multiplied by the neighboring-gap derivatives, at indices $k-1,k+1$ when present, and by the corresponding differences in (33). It is supported where that neighboring gap lies in $[s,2s]$. Common scalar coefficients cancel; the actual stopped positions and suffixes need an additional comparison. This identity does not assert that such actual operator differences vanish.

The completed new step is (1): actual first-fast and scalar-suffix transport, canonical reconstruction with free-graph control, and the resulting grouped current. The two retained terms (28) and (31), including (32), remain the angular obstruction. No conclusion about the full stopped-current sign or the finite-mass positive point spectrum follows yet.
