# Finite source and canonical coefficient in the quadratic slice

## Result

The actual quadratic-slice coefficient has a new intermediate canonical bound

$$
\boxed{
q_s[J^*u]\le C\left(\|Du\|^2+\frac h{s^2}\|u\|^2\right).
}
\tag{1}
$$

Its additive floor is $h/s^2\asymp N^{-3}$, still above the original mass scale $h^{5/3}\asymp N^{-10/3}$. The proof separates the bounded leading even vacuum source from the actual differential metric source, while retaining the full original complementary charge and its minimal domain. It does not obtain (1) by filtering a coefficient and assuming that its actual Schur energy was preserved.

A further native-domain triangular identity reduces the double low-window static return to one finite fast-fiber trial, with error $O(\sqrt h/s^{3/2})$ in charge. The leading finite-fiber Clifford coefficient is controlled, including its complex phase, full Gauss, graph Spin and normal-quadratic contributions. The remaining unproved comparison is the quadratic slow metric compressed between the two finite trial columns. A mass-order filtered coefficient theorem is stated conditionally on exactly that comparison. No complete quadratic mass-order transfer is asserted here.

This is a fifty-fifth-batch derivation. The [actual source calculation](core-quadratic-covariant-source.md) supplies the new metric column and leading directional identity. The accepted [bulk derivative estimate](core-quadratic-bulk-derivative.md) supplies the actual complementary-vector row, and the [native covariant-return theorem](core-quadratic-covariant-return.md) supplies the actual parity form, shifted cokernel and reciprocity. The component-slice [combined-return calculation](core-gap-combined-return.md) motivates the filtered comparison, but its finite source and special derivative identities are not assumed for the quadratic slice.

## Actual operator and domain

Retain the inherited parameters

$$
h=(N^2-1)^{-1},\qquad
s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad \varepsilon=h/s,\qquad
m=2k\ell,\quad k\le K.
\tag{2}
$$

All external gaps, radius bounds, the selected-symbol and Slater-graph buffers, and the peeled-rank bound are fixed. The slow spinor-frame label is held fixed in every derivative. Let $D$ be the complete density-flattened, graph-rotated physical selected charge, and let $J$ be its normalized equivariant modified vacuum with the accepted interior fast cutoff in $|t|<Lr_0$, $r_0=C_0s^{-3/2}$. Write

$$
P=JJ^*,\quad Q=1-P,\quad
C=QD|_{\mathcal V},\quad \mathcal V=\mathcal F_Q,\quad
K=C^\dagger,\quad CK=\Pi,\quad KC=I\text{ on }\mathcal V.
\tag{3}
$$

Here $\mathcal V$ is the original minimal physical complementary domain. It is parity stable; $C$ is closed and symmetric, with

$$
\|Cw\|\ge\gamma\|w\|,\qquad
\gamma\asymp\sqrt\lambda,\qquad \|K\|\le\gamma^{-1}.
\tag{4}
$$

No self-adjoint or surjective complementary realization is introduced. Let $S$ be the ordinary physical canonical slow charge with its global self-adjoint realization, and set $A_0=J^*DJ$. The physical slow form is $q_s[f]=\|Sf\|^2$ with the parent parameters (2).

For fast parity $\Gamma$, define $A=C_+$ and $F=C_-$. The accepted actual parity form is

$$
H=C^*C=H_d^{1/2}(I+W)H_d^{1/2},\qquad
H_d=F^\sharp F+A^\sharp A,\qquad
\|W\|\le Cs^{-1/2},\quad \Gamma W\Gamma=-W.
\tag{5}
$$

The sharp denotes the form adjoint on $\mathcal V$. All inverse factors below have their form meaning on this same domain.

## Complete finite even source

The slow Clifford index $\mu$ ranges over the entire $16\dim\mathfrak k$-dimensional slow fermion space. It is not restricted to $\operatorname{ran}C_s$. Write the leading even normal operator as

$$
G_0=S+hV,\qquad V=\sum_\mu\theta_\mu V_\mu,
\qquad
B_0=QG_0J=h\sum_\mu\theta_\mu n_\mu.
\tag{6}
$$

Each $V_\mu$ is an even quadratic fast operator, including symmetric quadratic differential operators. The formula includes the intrinsic transport, linear shear, full Gauss and density combination, normal quadratic curvature and graph Spin contribution. Its centered coefficient is
$n_\mu=Q(V_\mu J-i\mathsf D_\mu J)$, where $\mathsf D_\mu=\sum_a(C_s)_{\mu a}\partial_a$.

An explicit ledger prevents the graph or phase terms from being lost. Temporarily use the uncut section $\Omega'$ and $t=\sqrt\varepsilon x$. Let $\widehat E'=E'/\sqrt\lambda$, let $S_1(x)$ be the linear graph Spin generator with $[S_1,\theta_s(c)]=-\theta_f(T_xc)$, and let $Y_a^{\rm old}$ be the symmetric pre-graph linear shear. Let $\mathfrak G_0$ be the $z=0$ symmetric full Gauss/density cubic. Then

$$
\begin{aligned}
B_0/h=Q\biggl[&-i\sum_a\theta_s(C_se_a)
(\nabla_a^{\rm intr}+Y_a^{\rm old})\Omega'
+\mathfrak G_0\Omega'
+\theta_s(B_{s2}(E_bx))\Omega'\\
&-\widehat E'S_1\Omega'
+\frac12\theta_s(T_x^*T_xB_{s0})\Omega'\biggr].
\end{aligned}
\tag{7}
$$

The density is already combined with the full Gauss generator in $\mathfrak G_0$; it is not added a second time. The graph terms follow from

$$
[S_1,\widehat E_0]
+\tfrac12[S_1,[S_1,\theta_s(B_{s0})]]
=[S_1,\widehat E']
-\tfrac12[S_1,[S_1,\theta_s(B_{s0})]],
\tag{8}
$$

and $\widehat E'\Omega'=0$. Its vanishing diagonal commutator does not discard its off-vacuum column.

Every centered term in (7) has total fast creation degree two. Gaussian differentiation and shear create a boson pair; Slater differentiation and the Gauss cubic create a fermion pair. Normal quadratic curvature creates a boson pair. The vector $S_1\Omega'$ is a boson–fermion pair, and the modified linear supersymmetric oscillator $E'$ preserves total occupation. Thus

$$
n_\mu=	frac12a^*K_\mu^Ba^*\Omega'
+\tfrac12f^*K_\mu^Ff^*\Omega',\qquad
\sum_\mu\|n_\mu\|^2\le CNm,\qquad
\boxed{\|B_0\|\le C\sqrt h.}
\tag{9}
$$

The bosonic phase and actual Slater polarization are part of these formulas. Centering removes their scalar vacuum component but not their pair creation. This degree statement is specific to $B_0$: the complete even charge can have higher slow Clifford degree, and the quadratic metric acting on $\nabla\Omega'$ produces degree-four fast terms.

Every pair coefficient is a finite sum or uniformly absolutely integrable combination of words $UT_\mu V$ with bounded background matrices. The insertion $T_\mu$ is the rectangular Lie/Jordan action with fixed spin copies. The corrected selected inverse, Gaussian covariance, occupied sign and graph matrices occur inside the bounded factors. A background derivative inserts one more color matrix. In particular their positive Gram bound is

$$
\left\|\sum_\mu n_\mu z_\mu\right\|^2
\le C\sum_\mu w_\mu\|z_\mu\|^2,
\qquad w_\mu=\ell,k,N
\tag{10}
$$

on the peeled, bulk and relative-center components. It holds for unrelated slow-spinor-valued $z_\mu$. Restoring the buffered cutoff in (7) and centering with the actual $Q$ changes its finite-degree description only by the accepted exponentially small errors.

## Source separation and actual row

Split the exact off-diagonal blocks as

$$
B=QDJ=B_0+b,\qquad
R=J^*D|_{\mathcal V}=B_0^*+r.
\tag{11}
$$

The remainder contains the complete metric differential source, its moving-vacuum and symmetric-ordering terms, the odd source, and the higher normal terms. It does not alter the operator $C$ in (3).

For the metric source, the new actual calculation proves

$$
\|B_{\rm met}f\|^2
\le C\left(N^{-3}\|Sf\|^2+N^{-7/2}\|f\|^2\right).
\tag{12}
$$

Its bulk principal part follows from the real ambient Hermite bank and output-side Clifford estimate, rather than from the row on an already captured vector. The fixed number of peeled/center derivatives cost $N^{-3}K_I(f)$, and ordinary physical positivity gives $K_I(f)\le C(\|Sf\|^2+\lambda\|f\|^2)$. The unprojected metric times the vacuum derivative has squared budget
$h^2\varepsilon^2N^3N^2=O(N^{-4})$; this includes the Gaussian phase, Slater pair and complete shear. Its ordering and moving-bank terms have the same bound. The fourth-and-higher metric principal part costs $O(N^{-5})(\|Sf\|^2+\|f\|^2)$.

The remaining source terms satisfy smaller bounds. The actual fast-odd source is $O(N^{-7/4})$ and is bounded because the graph identity removes every slow derivative from $D_-$. The even higher curvature, connection and shear columns have sizes bounded by

$$
s\varepsilon^2m^2+hN\varepsilon m+h\varepsilon m^2
=O(N^{-5/2}).
\tag{13}
$$

Their slow Clifford degree need not equal one. The metric acting on the moving vacuum contributes $O(h)$ and is already included in (12). Consequently, on the buffered physical canonical core,

$$
\boxed{
\|bf\|\le C N^{-3/2}\|Sf\|+CN^{-7/4}\|f\|.
}
\tag{14}
$$

For the actual vector $u$, put $\eta=J^*u$, $w=Qu$, $\mathcal Q=\|Du\|^2$, and $\mathcal M=\|u\|^2$. The accepted direct actual metric row and the bounded odd/higher rows give

$$
\boxed{
\|rw\|\le CN^{-3/2}\sqrt{\mathcal Q}
+CN^{-7/4}\sqrt{\mathcal M}.
}
\tag{15}
$$

Equations (14) and (15) have different scopes: (14) is a source on an ordinary physical coefficient; (15) is a row on the actual complementary vector. Neither is promoted to an unrestricted estimate of $rKB_0$.

The complete diagonal obeys

$$
\boxed{
\|(A_0-S)f\|
\le CN^{-3/2}\|Sf\|+CN^{-7/4}\|f\|.
}
\tag{16}
$$

The mean metric and the complete leading diagonal connection have the accepted stronger squared bound $CN^{-3}\|Sf\|^2+CN^{-4}\|f\|^2$. Equation (12) controls the remaining moving/ordering compression, while (13) and the higher metric control the higher terms. The odd diagonal vanishes by fast parity. In particular no off-diagonal fluctuation is estimated by its diagonal expectation.

## Actual directional identity

The leading source has an identity on the full slow fermion space. Write

$$
S=\sum_\mu\theta_\mu d_\mu,\quad
d_\mu=-ih\mathsf D_\mu+v_\mu,
\quad v=sB_{s0},\quad A_{00}=J^*G_0J.
\tag{17}
$$

The actual source note proves

$$
QG_0QB_0+B_0A_{00}
=h\sum_\mu n_\mu d_\mu+\mathcal R_0,
\qquad \|\mathcal R_0\|\le Ch.
\tag{18}
$$

For completeness its exact residual is

$$
\begin{aligned}
\mathcal R_0={}&-\tfrac{h^2}{2}Q\Delta_bJ
-ih^2Q\sum_\mu V_\mu\mathsf D_\mu J\\
&-ih^2Q\sum_{\mu,\nu}\theta_\mu\theta_\nu
(\mathsf D_\mu V_\nu)J+h^2QV^2J.
\end{aligned}
\tag{19}
$$

The complete finite-Fock word budgets bound every bracket in (19) by $CN^2$. They use the actual gapped Gaussian and Slater matrices and do not require pointwise curvature $O(s^{-1})$ on the enlarged slow cutoff. The directional Gram (10) and the physical weighted kinetic/potential estimate imply

$$
\sum_\mu w_\mu\|d_\mu f\|^2
\le C\left(N\|Sf\|^2+\|f\|^2\right).
\tag{20}
$$

Here the peeled potential and kinetic carry their fixed-rank Yukawa floor $\lambda$, whereas the bulk floor is $\lambda\ell^{3/2}=O(1)$. Thus the $v_\mu$ term and the original physical Gauss law are retained.

Passing to the actual even operator $A$ in (5) still gives the sufficient source bound

$$
\boxed{
\mathcal P=A^\sharp B_0+B_0A_0,\qquad
\|\mathcal P f\|
\le Ch\left(\sqrt N\|Sf\|+\|f\|\right).
}
\tag{21}
$$

Here are the additional estimates for that passage. On fixed occupation, the quadratic metric has coefficient row $O(\varepsilon N^{3/2})=O(N^{-1})$. Its action on the principal part $B_0p f$ costs at most $CN^{-1}\sqrt h\sqrt{K_{\rm all}(f)}\le Ch(\|Sf\|+\|f\|)$. The summed derivative budget $\sum_a\|\nabla_aB_0\|^2\le Ch^2N^4$ follows from one extra insertion and the moving degree-two basis. The differentiated $B_0$ term therefore costs at most $ChN^{-1}(hN^2)\|f\|=O(N^{-3})\|f\|$. Metric ordering is bounded by the same or a smaller scale. The even higher fixed-band multipliers in (13) contribute less than $Ch\|f\|$. Finally $B_0(A_0-A_{00})$ is controlled by (9), (12), and the diagonal bounds. These terms are absorbed on the right of (21). No second slow derivative occurs because $B_0$ is a multiplication column.

The equality in (21) starts as a form-dual identity. Its stated $L^2$ bound is supplied by (18)–(20) and these actual remainder estimates, rather than inferred from the relative parity form.

## Bounded-source reconstruction

The accepted coefficient already belongs to the physical canonical graph domain. Equations (11), (14), and (16) show on the buffered core that

$$
\|DJf\|^2=\|A_0f\|^2+\|Bf\|^2
\le C(\|Sf\|^2+\|f\|^2).
\tag{22}
$$

Approximation and actual charge closure imply $J\eta\in\operatorname{Dom}D$ and $w\in\mathcal V$. Hence $w=KCw$ is legitimate in the original minimal domain.

Define

$$
T_0=A_0-B_0^*KB_0.
\tag{23}
$$

This comparison charge uses a bounded source; it is not the full Schur charge of $D$. Its exact relation to the actual vector is

$$
\begin{aligned}
Cw&=QDu-B_0\eta-b\eta,\\
T_0\eta
&=J^*Du-B_0^*KQDu+B_0^*Kb\eta-rw.
\end{aligned}
\tag{24}
$$

There is no range-defect term in (24): it uses $KCw=w$, not $CK=I$. Let

$$
\alpha=s^{-1/2},\quad \beta=\sqrt h,\quad
\delta=\frac{\sqrt h}{s},\quad
\rho=\frac{\sqrt h}{s^{3/2}}\asymp N^{-7/4}.
\tag{25}
$$

Since $\|B_0^*K\|\le C\beta/\gamma\le C\alpha$, equations (14), (15), and (24) give

$$
\|T_0\eta\|
\le C\sqrt{\mathcal Q}
+CN^{-7/4}\|S\eta\|+C\rho\sqrt{\mathcal M}.
\tag{26}
$$

The metric remains inside $C,K$ throughout this equation. Its separately identified source and actual-vector row are paid explicitly.

## Intermediate canonical floor

Set

$$
L_d=B_0^*H^{-1}B_0\ge0,
\qquad \|L_d\|\le C\beta^2/\gamma^2\le C/s.
\tag{27}
$$

The form identity $K=H^{-1}(F^\sharp+A^\sharp)$ and (21) give

$$
B_0^*KB_0
=B_0^*H^{-1}F^\sharp B_0
+B_0^*H^{-1}\mathcal P-L_dA_0.
\tag{28}
$$

In the first term both outside factors are even, so only the parity-odd part of $H^{-1}$ contributes. From (5), that part is
$-H_d^{-1/2}W(I-W^2)^{-1}H_d^{-1/2}$.
The bounded form contractions therefore imply

$$
\|B_0^*H^{-1}F^\sharp B_0\|
\le C(\beta/\gamma)\alpha\beta
\le C\delta.
\tag{29}
$$

The directional term has bound

$$
\|B_0^*H^{-1}\mathcal P f\|
\le C\frac{\beta h}{\gamma^2}
(\sqrt N\|Sf\|+\|f\|)
\le C\sqrt h\|Sf\|+C\delta\|f\|.
\tag{30}
$$

Combining (16), (27)–(30) yields the full output graph estimate

$$
\boxed{
V_0=T_0-S,\qquad
\|V_0f\|\le Cs^{-1}\|Sf\|+C\delta\|f\|.
}
\tag{31}
$$

Insert (31) into (26). Both small coefficients multiplying $\|S\eta\|$ are absorbed for large $N$, proving

$$
\boxed{
\|S\eta\|\le C(\sqrt{\mathcal Q}+\delta\sqrt{\mathcal M}),\qquad
\|T_0\eta\|\le C(\sqrt{\mathcal Q}+\rho\sqrt{\mathcal M}).
}
\tag{32}
$$

This proves (1). The simultaneous absorption needs the previously known graph membership, but not the numerical value of its old $O(h)$ floor. In particular it improves the original unfiltered actual coefficient. Put
$\widetilde{\mathcal Q}=\mathcal Q+\rho^2\mathcal M$ for its subsequent comparison-charge input.

## Actual finite trial

On the uncut fast fiber define $Y_0=E'^\dagger B_0$. The oscillator is the actual modified selected $E'$, including its scalar Gauss shift and curvature modification. In its Gaussian/Slater polarization it preserves total occupation. Thus $Y_0$ is an odd boson–fermion pair column, with

$$
E'Y_0=B_0,\qquad
\|Y_0\|\le C\alpha,
\qquad
Y_0=\frac h{\sqrt\lambda}\sum_\mu\theta_\mu
\mathsf{BF}(L_\mu)\Omega'.
\tag{33}
$$

The coefficient matrices $L_\mu$ retain the one-insertion word structure. The pair inverse uses uniformly gapped positive frequencies through

$$
\mathscr L^{-1}M
=\int_0^\infty e^{-t\Omega_1}M e^{-t\Omega_2}\,dt,
\qquad \Omega_j\ge cI.
\tag{34}
$$

This proves uniformity at coincident frequencies without choosing frequency eigenvectors. Restore the accepted fast cutoff; the odd column is already perpendicular to the even cut vacuum. Its finite moments and derivatives change only by exponentially small terms. The resulting equivariant $Y_0$ maps the buffered physical canonical core into $\mathcal V$.

The actual fast-odd operator has no slow derivative. On every fixed occupation window $\Pi_{\le M}$,

$$
\|(D_--E')\Pi_{\le M}\|
\le C_M\left(h\sqrt\varepsilon m^{3/2}
+s\varepsilon^{3/2}m^{3/2}
+hN\sqrt{\varepsilon m}\right)
\le C_MN^{-7/4}.
\tag{35}
$$

These are respectively the quadratic fast kinetic correction, cubic fast potential, and odd Gauss/Spin term. Therefore

$$
\boxed{\|(FY_0-B_0)f\|\le Ch\|f\|.}
\tag{36}
$$

The complete even trial also has

$$
\boxed{
\|AY_0f\|\le C\alpha\|Sf\|+C\sqrt{h/s}\|f\|,
\qquad \sum_a\|\nabla_aY_0\|^2\le CN^2/s.
}
\tag{37}
$$

To prove the first estimate, move $S$ through the one slow Clifford factor in (33). The anticommutator creates a directional pair column controlled by (20), with prefactor $h/\sqrt\lambda$. The ordered derivative coefficient has two color insertions. The Clifford-color contraction and fixed-degree pair norm are bounded by $CN^2$, so its cost is $h^2N^2/\sqrt\lambda=O(\sqrt{h/s})$. The common Berry phase is retained in this bound. The finite-occupation multiplier in $G_0-S$ has norm $O(hN)$ and gives the same cost on $Y_0$. The actual metric principal row has norm $O(N^{-1})$; applied to $Y_0p f$ and to the derivative budget in (37), it is also bounded by the displayed right side. The higher even terms are smaller. Ordinary physical kinetic/potential estimates are applied to $f$ only, not to a nonphysical fast-valued trial.

## Native triangular compression

Choose a real invariant slow cutoff $\chi$ supported in the same safe fixed-gap neighborhood, with $\chi\eta=\eta$ and $\|[S,\chi]\|\le C_\chi h$. No $s^{-1}$ curvature-width cutoff is used. The intermediate estimate (32) now permits the fixed window

$$
a=c_a\sqrt h,\qquad E_a=1_{[-a,a]}(S),\qquad
\Omega=\chi E_a.
\tag{38}
$$

The output is interior, and $\|S\Omega\|\le C\sqrt h$. Define

$$
B_1=B_0-CY_0,\quad R_1=B_0^*-Y_0^*C,\quad
A_1=A_0+Y_0^*AY_0,\quad d_0=(I-\Pi)B_0.
\tag{39}
$$

Parity removes $B_0^*Y_0$, $Y_0^*B_0$, and $Y_0^*FY_0$. Expansion on the original core gives the exact identity

$$
\boxed{T_0-A_1=-R_1KB_1+Y_0^*d_0.}
\tag{40}
$$

It uses only $KCY_0=Y_0$ and $CKB_0=\Pi B_0$. To fix the weak row's domain explicitly, symmetry of $C$ and $Y_0\Omega\subset\mathcal V$ imply
$\Omega^*R_1=(B_1\Omega)^*$ on $\mathcal V$.
Since $KB_1\Omega$ also maps into $\mathcal V$,

$$
\Omega^*(T_0-A_1)\Omega
=-(B_1\Omega)^*K(B_1\Omega)+(Y_0\Omega)^*d_0\Omega.
\tag{41}
$$

Equations (36)–(38) give $\|B_1\Omega\|\le C\sqrt{h/s}$. The native shifted-cokernel theorem applies to the buffered output $B_0\Omega$ and gives $\|d_0\Omega\|\le Ce^{-cs}\beta$. Hence

$$
\boxed{
\|\Omega^*(T_0-A_1)\Omega\|
\le C\gamma^{-1}(h/s)+Ce^{-cs}\alpha\beta
\le C\rho.
}
\tag{42}
$$

This is an actual inverse comparison. The inverse is never replaced by a frozen oscillator, and no charge image receives a new boundary condition. A second finite trial and a second variational comparison are unnecessary for this bounded-source interface.

## Leading local Clifford metric

Set $L_{\rm tr}=Y_0^*Y_0$. It is positive and $\|L_{\rm tr}\|\le C/s$; it is not identified with the different metric $L_d$ in (27). The exact fiber Clifford identity is

$$
\boxed{
Y_0^*\theta_\nu Y_0-L_{\rm tr}\theta_\nu
=-\frac hs\sum_\mu\theta_\mu g_{\mu\nu},\qquad
g_{\mu\nu}=\lambda\langle n_\mu,(E'^\dagger)^2n_\nu\rangle.
}
\tag{43}
$$

It follows from $[\theta_\nu,Y_0]=-hE'^\dagger n_\nu$ and the CAR normalization $\{\theta_\mu,\theta_\nu\}=\delta_{\mu\nu}$. The matrix $g$ can be complex. Its derivative side is contracted with $C_s$ and its potential side with the complete $B_{s0}$, without projecting away other slow fermion directions.

Pair normal ordering and (34) express its coefficients as finite sums or uniformly integrable families of
$\operatorname{Tr}(T_\mu U T_\nu V)$.
Writing the color insertion map as $\mathsf T$ gives

$$
g=\mathsf T^*\mathcal R\mathsf T,
\quad \|\mathcal R\|\le C,
\qquad g^*g\le CN\operatorname{diag}(w_\nu).
\tag{44}
$$

For the variable coefficient, the two color contractions
$\sum T_aXT_a^*$ and $\sum\operatorname{Tr}(T_aX)T_a$
have completely bounded norm $CN$. The second is the sum of the two partial-trace maps and the relative-center trace. A derivative inserts one additional $T_a$. Together with $\|\sum\theta_\mu T_\mu\|\le C\sqrt N$, this bounds the ordered first-derivative Clifford coefficient by $CN^3$ and the divergence by $CN^{5/2}$. Squaring the symmetric kinetic operator, keeping its scalar second-order form, and using Young's inequality gives

$$
\left\|\sum_{\mu,a}\theta_\mu g_{\mu,C_se_a}p_af\right\|^2
\le CN\mathcal K_{\rm an}[f]+Ch^2N^5\|f\|^2,
\tag{45}
$$

where $\mathcal K_{\rm an}[f]\le C(N\|Sf\|^2+\|f\|^2)$. The real and imaginary parts are treated separately; a complex Gram is not treated as a real Clifford metric. The potential part uses (20) and (44). Therefore

$$
\boxed{
\left\|\frac hs D_gf\right\|
\le C\frac{hN}{s}\|Sf\|+Ch\|f\|.
}
\tag{46}
$$

This uses the actual one-insertion pair coefficients from (7); the finite spin copies only change the constant.

For $Y_0^*G_0Y_0$, retain the common vacuum diagonal $A_{00}$ first. Equation (43) gives its principal difference from $L_{\rm tr}A_{00}$. The remaining coefficient derivatives and pair-to-pair multipliers contain at most three Clifford-color insertions. Their norm is at most $CN^{3/2}m$, and their actual prefactor is $h^2/s$, giving $O(h)$. Pair-raising and pair-lowering operators have no degree-two-to-degree-two matrix element. Scalar phase terms either belong to the retained vacuum diagonal or to the same color contractions; they are not set to zero. Thus

$$
\boxed{
\|[Y_0^*G_0Y_0-L_{\rm tr}A_{00}]f\|
\le C(hN/s)\|Sf\|+Ch\|f\|.
}
\tag{47}
$$

The even higher nonmetric terms in (13), multiplied by $\|Y_0\|^2$, are smaller. The metric acting on $\nabla Y_0$ and its symmetric ordering have bound $O(h)$ or better using (37), the metric row $O(N^{-1})$, and its divergence budget. The higher-normal metric principal row is also smaller. The leading quadratic metric acting on the ordinary derivative of $f$ is the remaining term.

## Remaining finite metric

Write the actual symmetric quadratic slow metric differential as $\mathscr M_2$. The unresolved comparison can be isolated as

$$
\mathscr T_{\rm tr}=Y_0^*\mathscr M_2Y_0,
\qquad
\boxed{\ \|\Omega^*\mathscr T_{\rm tr}\Omega\|\ \stackrel{?}{\le}\ C\rho.\ }
\tag{48}
$$

Its moving-column and ordering pieces are covered above; the open part is the variable principal coefficient
$Y_0^*\theta_s(C_sM_2(z)e_a)Y_0p_a$.
The actual source estimate (12) has a vacuum $J$ on its source side and does not directly apply to this excited pair column on both sides.

There is a favorable frozen symbol. Fixed-degree Gaussian multiplication and the real Clifford identity give

$$
\|Y_0^*\theta_s(C_sM_2p)Y_0\|
\le\frac C s\left(\mathbb E|M_2p|^2\right)^{1/2}
\le\frac{C\varepsilon\sqrt N}{s}
\left(\ell|p_A|^2+k|p_B|^2+N|p_0|^2\right)^{1/2}.
\tag{49}
$$

It is a symbol estimate for a single real covector. The slow-spin coefficient after the pair compression can have Clifford degree three, so the vacuum-bank output cancellation of the preceding bulk theorem does not automatically extend to it. A variable-operator comparison retaining its coefficient derivatives or an additional exact graph cancellation is still needed. The unrestricted Hilbert–Schmidt row estimate alone gives only an $O(N^{-3/2})$ additive charge bound, above $\rho\asymp N^{-7/4}$. Equation (49) is not promoted to the missing operator bound.

If (48) is proved, equations (16), (42), and (47) imply

$$
\|\Omega^*[T_0-(I+L_{\rm tr})S]\Omega\|\le C\rho.
\tag{50}
$$

The following theorem records precisely what that remaining estimate would finish.

## Conditional filtered coefficient

Assume (48), and define the ordinary physical compactly supported coefficient

$$
\eta_{\rm new}=\chi E_a\eta,\qquad \eta=J^*u.
\tag{51}
$$

Then

$$
\boxed{
\begin{aligned}
q_s[\eta_{\rm new}]&\le C\left(\mathcal Q+\frac h{s^3}\mathcal M\right),\\
\|\eta-\eta_{\rm new}\|^2
&\le C\left(\mathcal Q/h+s^{-2}\mathcal M\right).
\end{aligned}
}
\tag{52}
$$

Here is the proof, so that the conditional statement does not hide a filter-domain issue. Put $r_\eta=\eta-\Omega\eta$. Since $\chi\eta=\eta$, the intermediate bound (32) gives

$$
r_\eta=\chi(1-E_a)\eta,\qquad
\|r_\eta\|\le\frac C a
(\sqrt{\widetilde{\mathcal Q}}+\delta\sqrt{\mathcal M}).
\tag{53}
$$

The full output estimate (31) gives $\|V_0\Omega\|\le C\delta$. Symmetry of the local operator $A_0-S$ gives, up to the harmless overall sign,

$$
\Omega^*V_0r_\eta-(V_0\Omega)^*r_\eta
=\pm(B_0\Omega)^*(K-K^*)B_0r_\eta.
\tag{54}
$$

Move the bounded skew-adjoint middle factor to the buffered low source. Native reciprocity gives
$\|(K-K^*)B_0\Omega\|\le Ce^{-cs}\beta/\gamma$.
Because $B_0$ is bounded, the high-frequency factor obeys simply $\|B_0r_\eta\|\le C\beta\|r_\eta\|$. Thus

$$
\|\Omega^*V_0r_\eta\|
\le C(\delta/a)\sqrt{\widetilde{\mathcal Q}}
+C(\delta^2/a)\sqrt{\mathcal M}
+\text{exponentially small terms}.
\tag{55}
$$

Apply $\Omega^*$ to the known vector $T_0\eta$ from (32) and split only $V_0$:

$$
\Omega^*T_0\eta
=SE_a\eta-E_a[S,\chi]\eta
+\Omega^*V_0\Omega\eta+\Omega^*V_0r_\eta.
\tag{56}
$$

By (50), the middle term is $\Omega^*L_{\rm tr}S\Omega\eta+O(\rho\sqrt{\mathcal M})$. Its norm is at most $Cs^{-1}\|S\Omega\eta\|$, which is absorbed without commuting $L_{\rm tr}$ through $S,\chi,E_a$. Therefore

$$
\|S\eta_{\rm new}\|
\le C\left[\sqrt{\widetilde{\mathcal Q}}
+(\rho+h+\delta^2/a)\sqrt{\mathcal M}\right].
\tag{57}
$$

Now $\delta/a=O(s^{-1})$, $\delta^2/a\asymp h$, and $\rho^2=h/s^3$. Equations (53) and (57) prove (52). The physical spectral projection and invariant cutoff preserve Gauss; the cutoff restores the original interior support, and spectral calculus supplies canonical graph membership. No estimate asserting preservation of $T_0$ or full Schur energy by the filter is used.

The intermediate step is essential for this fixed window. Starting only with the older $O(h)$ floor would leave a nonvanishing norm tail at $a=c_a\sqrt h$. A growing initial window also introduces a larger tail term in the reciprocity argument. Equation (32) avoids that issue on the original actual coefficient before filtering.

## Scope and source

The closed new conclusions are the complete finite leading source (7)–(10), its separation from the actual differential source, the actual directional bound (21), the bounded-source reconstruction (24), the original-coefficient intermediate estimate (32), the finite trial bounds (36)–(37), and the native triangular double-window comparison (42). The leading finite local Clifford metric (47) is controlled. The actual excited-pair quadratic metric comparison (48) remains open, so (52) is conditional and the unconditional complete canonical floor is exactly (1).

The unit ENTRY was read in full for this batch. Two existing helpers were reused for the finite actual source/trial calculation and the bounded-source reconstruction/filter calculation; neither spawned further agents. The root and spinor-budget source calculation was read in full and is recorded in the linked new source note. Temporary derivations were read before synthesis. The previously accepted proofs were used at their stated scope, without independent re-audits.

No external literature, numerical research computation, other research unit, partner-local or partner-linked source, excluded batch-30 material, or forum exchange was used. Only this new note was edited by this task. Work is being closed at the requested natural batch boundary; the remaining metric interface is recorded rather than replaced by a frozen-symbol assertion.

## Fifty-sixth-batch continuation

The [pair-metric theorem](core-quadratic-pair-metric.md) now proves the operator comparison (48), so the filtered conclusion (52) is unconditional at the stated fixed-channel scope. It also retains a universal leading energy constant two, assembles the actual scalar family and gives slow-diagonal and strict canonical mass-window consequences. The original unfiltered estimate and proofs above retain their stated scopes.
