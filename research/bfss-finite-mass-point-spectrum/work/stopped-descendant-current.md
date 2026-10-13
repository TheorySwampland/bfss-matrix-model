# Radial sign in the actual descendant current

The thirty-sixth-batch [angular-current note](stopped-angular-current.md) makes the local diagonal insertion perturbative by an actual weighted potential estimate and suffix reconstruction. It also derives the original angular Ward identity on a compact chart core. The present radial square and its stopped-energy cost remain in force; the angular partition second derivative, bare-row domain and stopped-position form are still open.

## Result and scope

The radial part of the actual descendant-free current can be reduced to the favorable canonical square. The coefficient comparison is in the full canonical charge graph, hence also in the free derivative graph. It uses the original fast maps, angular weights, gates, moving floors, and later stopping maps; different terminal products are not identified.

The construction removes only a small radial-weight region from an auxiliary coefficient. The removed current is quantitatively small. On the remaining region, the auxiliary coefficient is obtained by applying the original exterior analysis to a bounded scalar multiple of the actual prefix. This permits the full slow/child charge comparison to control the derivative mismatch.

For each insertion and each $0<\tau<1/4$, the result has the form

$$
\boxed{
\mathcal J_{{\rm rad},k}
\ge c_0\|\sqrt{b}\,F_v\xi_{k,\tau}\|^2
-C\tau^{-2}E_{{\rm stop},v}[\eta_{{\rm ext},k}]
-C\delta^2E_o[\xi_{k,\tau}]
-\mathcal E_{k,N}(\tau,R).
}
\tag{1}
$$

Here $F_v$ is the original terminal descendant-free dilation, $b\ge0$ is the original decreasing-core radial coefficient, and $E_o$ is the complete outside canonical energy, including interacting spectators. The explicit budget below satisfies

$$
\limsup_{R\to\infty}
\frac{\mathcal E_{k,N}(\tau,R)}{q^2M^2}
\le C\delta^{-1}(\sqrt\tau+\tau)
\tag{2}
$$

at fixed rank and massive-band $q$. All constants are polynomial in $N$, $\delta^{-1}$, and $\tau^{-1}$ before that limit. One can therefore choose $\tau$ polynomially small in rank and then a polynomial floor to make the summed comparison error arbitrarily small.

This closes the actual radial coefficient comparison left in the previous three batches. It does not control the original angular current or the complete local diagonal contribution. Those terms remain in the actual descendant current and are specified below.

This is a thirty-fifth-batch derivation, pending review. The entry was reread in full. Inputs are [Compatibility of the stopped current limit](stopped-current-limit.md), [Actual transport of the stopped radial current](stopped-fast-transport.md), [Radial redistribution in the stopped geometric current](stopped-geometric-current.md), and the complete canonical strong comparison and source theorem in [Adaptive physical forest frame](adaptive-forest-frame.md) and [Recursive eigenstate source](recursive-eigenstate-source.md). The preceding derivations are unchanged; new forward links in the current-limit and fast-transport notes record the radial progress and remaining scope.

## Original exterior row

Fix insertion $k$ at ancestor $v$ and put $u=\eta_k$. Let

$$
\rho=\rho_1(r/R_c(s)),\qquad
R_c(s)^2=R^2+\delta^2|s|^2,
\qquad w=\rho_0^2=1-\rho^2.
\tag{3}
$$

The original scalar exterior weights are $\rho\chi_j$. Assemble their original fast maps and subsequent suffixes into the row contractions

$$
F_0u=(H_j\Gamma_j\chi_ju)_j,
\qquad F=F_0\rho,
\qquad \eta_{\rm ext}=Fu.
\tag{4}
$$

$F$ is exactly the exterior part of the original consecutive analysis. $F_0$ only omits its initial radial scalar factor; it is used as a bounded row and is not assigned a charge graph estimate. Its ordinary norm is at most one by the original angular square-sum identity and contraction of the fast maps and suffixes. Every $H_j$ retains its actual later core and exterior choices.

On the output of (4), let $\rho_f$ be the same radial formula in the surviving marked-ancestor and outside coordinates. Put

$$
h_\alpha=c_\alpha(d\rho),\qquad
h_{f,\alpha}=c_\alpha(d\rho_f),\qquad
\xi_0=F_0u.
$$

The free generator $F_v$ dilates all released relative centers descended from $v$ in each of these final rows. If the insertion instead takes its original core component, $v$ is stopped and has no released descendants; that component has $F_v=0$. Thus there is no core radial contribution to the descendant current.

The exact local geometric identity on the actual coefficient is the one already proved:

$$
U_{\rm geo}G_ku=-\Gamma L u+\Gamma\mathcal C d,
\qquad d=(I-\Gamma^*\Gamma)Vu.
\tag{5}
$$

The exterior radial row of $L$ is $-i\chi_jh_\alpha$. Its actual primitive descendant current is therefore

$$
\mathcal J_{{\rm rad},k}
=\frac{2q}{16}\sum_\alpha\operatorname{Im}
\langle-iF_0h_\alpha u\Gamma_\alpha,
F_v\eta_{\rm ext}\rangle,
\tag{6}
$$

where pairings use the weight-one free-generator domain. The feedback in (5) and the backward-coefficient replacement in (31)--(32) of the limit note are retained in the separately controlled five-halves remainder.

The actual radial transport estimate gives

$$
\|\Omega^{5/2}(F_0h_\alpha-h_{f,\alpha}F_0)\|
\le P_{h,N}.
\tag{7}
$$

The proof of that estimate applies to this row: omitting $\rho$ leaves the angular row contraction intact, and the nonzero radial difference still lies near the radial transition, where the original fast gap controls the total radius. All original collars and gates remain in $\Gamma_j$. Consequently (6) differs from

$$
\frac{2q}{16}\sum_\alpha\operatorname{Re}
\langle h_{f,\alpha}\xi_0\Gamma_\alpha,
F_v\eta_{\rm ext}\rangle
\tag{8}
$$

by at most $CqP_{h,N}R^{-3/2}M(E_{{\rm free},v}^{1/2}+NM/R)$. This is the improved free-current pairing from the preceding batch.

## Charge and scalar transport budget

Let $T_\alpha,T'_\alpha$ be the complete canonical charges on the input and output of $F$. They include every physical interacting child and spectator. The actual prefix equation gives

$$
T_\alpha u=qu\Gamma_\alpha+g_\alpha,
\qquad \|u\|\le M,
\qquad \|g_\alpha\|_{\rm rms}\le g_N(R)M,
\tag{9}
$$

where one may use $g_N(R)=L_N/R+S_N/R^{5/2}$. The existing canonical strong comparison, restricted to these actual exterior rows, has the all-form bound

$$
E_\alpha=T'_\alpha F-FT_\alpha,
\qquad
\|E_\alpha z\|_{\rm rms}
\le\kappa_N(R)\|T_\alpha z\|_{\rm rms}
+\lambda_N(R)\|z\|.
\tag{10}
$$

The conservative available choices are
$\kappa_N(R)=CN^{81/4}R^{-3/2}$ and
$\lambda_N(R)=CN^{18}/R$, after the existing radius conditions. Passing from the corrected strong comparison to the canonical charges adds the bounded retained correction; its inverse-radius rank cost is already dominated by this conservative $\lambda_N$. The same finite recurrence starts on any intermediate canonical product. Restricting a final direct sum to exterior descendants does not change these bounds because its projection commutes with the canonical charges.

For a smooth radial profile $a=a(r/R_c)$ with derivatives supported in the original transition interval, write $a_f$ for its surviving-coordinate formula and set

$$
W_a=Fa-a_fF,
\qquad
Z_{a,\alpha}=F c_\alpha(da)-c_\alpha(da_f)F.
$$

The actual scalar and Clifford transport results give

$$
\|W_a\|\le P_{a,N}R^{-2},
\qquad
\|Z_{a,\alpha}\|\le P_{h_a,N}R^{-5/2}.
\tag{11}
$$

The constants depend polynomially on fixed radial-profile derivatives and on rank. No angular derivative is added in (11). The exact graph identity is

$$
\boxed{
T'_\alpha W_a-W_aT_\alpha
=E_\alpha a-a_fE_\alpha-iZ_{a,\alpha}.
}
\tag{12}
$$

Both sides act on the canonical charge domain. This follows by expanding $T'F-FT$ and using $[T_\alpha,a]=-ic_\alpha(da)$. Equation (12), not a norm reconstruction estimate alone, supplies the missing free derivative control.

## Bounded radial reweighting

Choose a fixed smooth function $\beta:[0,\infty)\to[0,1]$ with $\beta=0$ on $[0,1]$ and $\beta=1$ on $[2,\infty)$. For $0<\tau<1/4$, put

$$
\beta_\tau=\beta(\rho/\tau),\qquad
b_\tau=\begin{cases}\beta_\tau/\rho,&\rho>0,\\0,&\rho=0,\end{cases}
\qquad c_\tau=1-\beta_\tau.
\tag{13}
$$

These are smooth scalar multipliers; $b_\tau$ is identically zero near the zero set of $\rho$. In particular there is no division of the actual coefficient by a vanishing profile. They obey

$$
\|b_\tau\|_\infty\le\tau^{-1},\qquad
\|\rho c_\tau\|_\infty\le2\tau.
\tag{14}
$$

Since the original radial profile is smooth and nonnegative, the one-dimensional estimate
$|\rho_1'|^2\le C\rho_1$ follows from its bounded second derivative. On the derivative support, $\Omega|d(r/R_c)|\le C\delta^{-1}$. Thus, for $H_N=C\delta^{-1}$ depending only on the original profile,

$$
\begin{aligned}
\|\Omega\,d b_\tau\|_\infty&\le C H_N\tau^{-3/2},\\
\|\Omega\rho\,d b_\tau\|_\infty&\le C H_N\tau^{-1/2},\\
\|\Omega\rho\,d c_\tau\|_\infty&\le C H_N\sqrt\tau,\\
\|\Omega\,d c_\tau\|_\infty&\le C H_N\tau^{-1/2},\\
\|\Omega h_{f,\alpha}(1-\beta_{\tau,f})\|&\le C H_N\sqrt\tau.
\end{aligned}
\tag{15}
$$

The last bound uses $\rho_f\le2\tau$ on the indicated support. These estimates are uniform over the actual output labels.

Define the auxiliary coefficient

$$
\boxed{
\xi_\tau=F b_\tau u=F_0\beta_\tau u.
}
\tag{16}
$$

It uses only the original analysis $F$ on a bounded gauge-invariant scalar multiple of the actual input. Its norm is at most $M$. From (9)--(10),

$$
T'_\alpha\xi_\tau
=q\xi_\tau\Gamma_\alpha+g_{\tau,\alpha},
\qquad
\|g_{\tau,\alpha}\|_{\rm rms}\le\gamma_\tau(R)M,
\tag{17}
$$

where a concrete budget is

$$
\begin{aligned}
\gamma_\tau(R)=C\bigg[
&g_N(R)+\frac{H_N}{\sqrt\tau R}
+\frac{\kappa_N(R)}\tau(q+g_N(R))\\
&+\frac{\kappa_N(R)H_N}{\tau^{3/2}R}
+\frac{\lambda_N(R)}\tau
\bigg].
\end{aligned}
\tag{18}
$$

For the first term use $F b_\tau=F_0\beta_\tau$, whose norm is at most one, rather than losing $\tau^{-1}$ on $g$. For the derivative term retain the original factor $\rho$ in $F[T,b_\tau]$ and apply the second line of (15). The remaining terms are exactly the strong error $E b_\tau u$. Hence $\gamma_\tau(R)\to0$ at fixed $N,\tau$, and $E_{\rm can}[\xi_\tau]^{1/2}\le(q+\gamma_\tau(R))M$.

## Actual free graph comparison

The mismatch needed in (8) has the exact decomposition

$$
\boxed{
z_\tau:=\eta_{\rm ext}-\rho_f\xi_\tau
=F c_\tau u+W_\rho b_\tau u.
}
\tag{19}
$$

Its ordinary norm is bounded by

$$
\|z_\tau\|\le
\left(2\tau+\frac{P_{\rho,N}}{\tau R^2}\right)M
=:Z_\tau(R)M.
\tag{20}
$$

The graph of the first term is controlled by (9)--(10), retaining $\rho c_\tau$ and $\rho\,dc_\tau$:

$$
\|T'_\alpha F c_\tau u\|_{\rm rms}
\le V_\tau(R)M,
$$

$$
\begin{aligned}
V_\tau(R)=C\bigg[
&\tau(q+g_N(R))+\frac{H_N\sqrt\tau}{R}\\
&+\kappa_N(R)
\left(q+g_N(R)+\frac{H_N}{\sqrt\tau R}\right)
+\lambda_N(R)\bigg].
\end{aligned}
\tag{21}
$$

For the second term, apply (12) to $a=\rho$ and $b_\tau u$. Put

$$
A_\tau(R)=\frac{q+g_N(R)}\tau
+\frac{C H_N}{\tau^{3/2}R}.
$$

Then

$$
\|T'_\alpha W_\rho b_\tau u\|_{\rm rms}
\le W_\tau(R)M,
$$

$$
\begin{aligned}
W_\tau(R)=C\bigg[
&\left(\frac{P_{\rho,N}}{R^2}+2\kappa_N(R)\right)A_\tau(R)
+\frac{\kappa_N(R)H_N}{\tau R}\\
&+\frac{2\lambda_N(R)}\tau
+\frac{P_{h,N}}{\tau R^{5/2}}
\bigg].
\end{aligned}
\tag{22}
$$

Therefore the actual common-output mismatch satisfies

$$
\boxed{
\|D_{{\rm free},\alpha}z_\tau\|
\le\|T'_\alpha z_\tau\|
\le(V_\tau(R)+W_\tau(R))M.
}
\tag{23}
$$

The first inequality is the canonical graded form decomposition, with all stopped interacting factors present. It is not an assertion that the physical child has a free gradient bound. At fixed $N,\tau$, the right side tends to $C\tau qM$, and the remaining terms tend to zero with their displayed polynomial rates.

The first slot in (8) also has a controlled comparison. Scalar transport through the bounded row $F_0$ gives

$$
\xi_\tau-\beta_{\tau,f}\xi_0=e_\tau,
\qquad
\|\Omega^2e_\tau\|\le P_{\beta,N}(\tau)M,
\tag{24}
$$

where $P_{\beta,N}(\tau)\le C_N\tau^{-1}$ is sufficient. Combining (15) and (24),

$$
\boxed{
\|\Omega h_{f,\alpha}(\xi_0-\xi_\tau)\|
\le C H_N\left(\sqrt\tau+\frac{P_{\beta,N}(\tau)}{R^2}\right)M.
}
\tag{25}
$$

No derivative of $e_\tau$ is used in (25).

## Favorable canonical radial square

In (8), replace its first coefficient by $\xi_\tau$ using (25), and replace its second coefficient by $\rho_f\xi_\tau$ using (19)--(23). The second replacement is valid at the derivative scale: since $h_f$ is inverse-radius and $|z_v|\le\Omega$,

$$
|\langle h_f\xi_\tau\Gamma_\alpha,F_vz_\tau\rangle|
\le C H_NM\left(
\|D_{\rm free}z_\tau\|+\frac NR\|z_\tau\|\right).
\tag{26}
$$

Let $K_{F,v}=C(E_{{\rm free},v}^{1/2}+NM/R)$, so that $\|\Omega^{-1}F_v\eta_{\rm ext}\|\le K_{F,v}$. Equations (7), (20)--(26) bound the complete replacement error by

$$
\begin{aligned}
\mathcal R_{\tau,N}(R)=Cq\bigg[
&\frac{P_{h,N}}{R^{3/2}}M K_{F,v}\\
&+H_N\left(\sqrt\tau+\frac{P_{\beta,N}(\tau)}{R^2}\right)M K_{F,v}\\
&+H_N\left(V_\tau(R)+W_\tau(R)
+\frac NR Z_\tau(R)\right)M^2
\bigg].
\end{aligned}
\tag{27}
$$

If including the separately retained compatibility feedback in (5), replace $P_{h,N}$ in the first line by $P_{h,N}+a_ND_N$.

The remaining expression is

$$
\frac{2q}{16}\sum_\alpha\operatorname{Re}
\langle h_{f,\alpha}\xi_\tau\Gamma_\alpha,
F_v(\rho_f\xi_\tau)\rangle.
$$

The derivative of $\rho_f$ in this expression has zero real part because $h_{f,\alpha}\Gamma_\alpha$ is self-adjoint. Since $2\rho_fh_{f,\alpha}=-c_\alpha(dw_f)$, it equals exactly

$$
-\frac q{16}\sum_\alpha\operatorname{Re}
\langle\xi_\tau\Gamma_\alpha,
J_{w,\alpha}\xi_\tau\rangle,
\qquad
J_{w,\alpha}=\tfrac12\{c_\alpha(dw_f),F_v\}.
\tag{28}
$$

Apply the proved canonical radial redistribution estimate to the forced vector (17). Write the marked surviving coordinates as $x_v=(y_v,z_v)$, with $y_v$ all stopped interacting descendants and $z_v$ their released free centers. Every outside factor remains in the spectator charge. With

$$
b=-\frac{w_0'(r_v/R_c)}{r_vR_c}\ge0,
$$

that estimate gives

$$
\begin{aligned}
-\frac q{16}\sum_\alpha\operatorname{Re}
\langle\xi_\tau\Gamma_\alpha,J_{w,\alpha}\xi_\tau\rangle
\ge{}&c_0\|\sqrt b\,F_v\xi_\tau\|^2
-C E_{{\rm stop},v}[\xi_\tau]
-C\delta^2E_o[\xi_\tau]\\
&-C\left(\delta^{-2}R^{-2}+\gamma_\tau(R)^2\right)M^2.
\end{aligned}
\tag{29}
$$

This use of the canonical estimate is now on an actual common output coefficient with a proved forcing bound. No individual stopped child is assigned an eigenvalue.

## Comparison to the actual stopped energy

The stopped energy on the right of (29) can be returned to the actual coefficient. Apply (11)--(12) to the smooth profile $b_\tau$, and write

$$
n_\tau=\xi_\tau-b_{\tau,f}\eta_{\rm ext}=W_{b_\tau}u.
$$

The notation $b_{\tau,f}$ means $\beta(\rho_f/\tau)/\rho_f$, extended by zero. Its profile jets and transport constants have polynomial bounds in $\tau^{-1}$; a common upper bound $C_N\tau^{-4}$ is sufficient for the derivatives used here. Let $H_{b,N}(\tau)$ bound $\Omega|db_\tau|$. Then

$$
\|T'_\alpha n_\tau\|_{\rm rms}\le\nu_\tau(R)M,
$$

$$
\begin{aligned}
\nu_\tau(R)=C\bigg[
&\frac{P_{b,N}}{R^2}(q+g_N(R))
+\frac{2\kappa_N(R)}\tau(q+g_N(R))\\
&+\frac{\kappa_N(R)H_{b,N}}R
+\frac{2\lambda_N(R)}\tau
+\frac{P_{h_b,N}}{R^{5/2}}
\bigg].
\end{aligned}
\tag{30}
$$

Let $S_v$ be the complete stopped internal charge of descendants of $v$. The canonical form decomposition controls $S_vn_\tau$ by (30), while $[S_v,b_{\tau,f}]$ is the ordinary scalar Clifford row. Hence

$$
\boxed{
E_{{\rm stop},v}[\xi_\tau]
\le 2\tau^{-2}E_{{\rm stop},v}[\eta_{\rm ext}]
+2\left(\frac{H_{b,N}}R+\nu_\tau(R)\right)^2M^2.
}
\tag{31}
$$

Combining (27), (29), and (31) proves (1), with the fully displayed budget

$$
\boxed{
\mathcal E_{k,N}(\tau,R)
=\mathcal R_{\tau,N}(R)
+CM^2\left[
\delta^{-2}R^{-2}+\gamma_\tau(R)^2
+\left(\frac{H_{b,N}}R+\nu_\tau(R)\right)^2
\right].
}
\tag{32}
$$

Equation (6) of the limit note gives $K_{F,v}\le C(q+N/R)M$, and (18), (21)--(22), and (30) give (2).

After summing insertions, $\sum_kE_{{\rm stop},v(k)}[\eta_{{\rm ext},k}]\le N E_{\rm stop}$. Also $E_o[\xi_{k,\tau}]\le(q+\gamma_\tau(R))^2M^2$. Thus the summed radial bound contains the actual stopped energy with coefficient $CN\tau^{-2}$, a nonnegative sum of the radial squares, and the controlled spectator term $C\delta^2N(q+\gamma_\tau(R))^2M^2$.

For example, the nonvanishing part of the summed comparison error is at most $CN\delta^{-1}\sqrt\tau\,q^2M^2$. Taking $\tau$ of order $\epsilon^2\delta^2N^{-2}$ makes it at most $\epsilon q^2M^2$; the remaining displayed terms are then small at a polynomial enlargement of $R$. At the original $\delta=(8\sqrt N)^{-1}$, this means $\tau$ of order $\epsilon^2N^{-3}$. The spectator-energy term in (29) is retained; its numerical coefficient is not silently absorbed into the desired error.

## Retained angular term

The original angular row of the local scalar connection is

$$
(L_{{\rm ang},\alpha}u)_j
=-i\rho\,c_\alpha(d\chi_j)u.
$$

Its corresponding primitive descendant current remains exactly

$$
\mathcal J_{{\rm ang},k}
=\frac{2q}{16}\sum_{\alpha,j}\operatorname{Im}
\langle H_j\Gamma_j[-i\rho\,c_\alpha(d\chi_j)]u\Gamma_\alpha,
F_{v,j}\eta_j\rangle.
\tag{33}
$$

The local diagonal $W^{\rm loc}$ supplies the other retained primitive contribution. Together with (33), it has not been removed by the radial argument. In particular the radial scalar transport identity (12) does not assert an analogous angular graph comparison: the angular functions and their output free fields still require their actual chart-dependent relation.

## Actual normalized free velocity

There is also a first-order comparison for the free field itself. It supplies a physical principal multiplier through an actual one-step refinement, although it does not yet estimate the quadratic angular current (33).

Write the complete canonical one-step relation as

$$
G=\Gamma V,\qquad Vu=(a_ju)_j,
\qquad E_\alpha=T'_\alpha G-GT_\alpha.
$$

Choose any subset $z_I$ of output free coordinates and let $F_I$ be its dilation. On each output row put

$$
C'_\alpha=\Omega'^{-1}c_\alpha(z_I),
\qquad
\mathcal L'_I=\Omega'^{-1/2}F_I\Omega'^{-1/2}.
$$

The norm of $C'_\alpha$ is at most $\sqrt\kappa$, where $\kappa$ is the fixed Clifford normalization. All physical interacting factors anticommute with this free Clifford position. The full canonical anticommutation relation is therefore

$$
\boxed{
\{T'_\alpha,C'_\alpha\}
=2\kappa\mathcal L'_I+R'_\alpha,\qquad
R'_\alpha=\frac{i}{2\Omega'^3}
[c_\alpha(x'),c_\alpha(z_I)],
\qquad \|R'_\alpha\|\le\frac{\kappa}{R}.
}
\tag{34}
$$

Thus none of the interacting charges has been omitted. With $M_\alpha=G^*C'_\alpha G$, the exact pullback of this identity is

$$
\boxed{
2\kappa G^*\mathcal L'_I G
=\{T_\alpha,M_\alpha\}
+E_\alpha^*C'_\alpha G
+G^*C'_\alpha E_\alpha
-G^*R'_\alpha G.
}
\tag{35}
$$

Here the anticommutator denotes the charge form

$$
\mathfrak a_C[u,v]
=\langle T_\alpha u,Cv\rangle
+\langle Cu,T_\alpha v\rangle;
$$

it does not require $Cu$ to lie in the operator domain of $T_\alpha$. The last three terms of (35) have total form bound

$$
\sqrt\kappa\bigl(
\|E_\alpha u\|\,\|v\|
+\|u\|\,\|E_\alpha v\|\bigr)
+\frac{\kappa}{R}\|u\|\,\|v\|.
\tag{36}
$$

Consequently the existing complete-charge strong comparison applies directly.

The pullback $M_\alpha$ has an explicit physical principal multiplier. In copied chart $j$, let

$$
\widetilde C_{j,\alpha}=U_j^*C'_{j,\alpha}U_j,
\qquad
\overline C_\alpha
=V^*\widetilde C_\alpha V
=\sum_j a_j^2\widetilde C_{j,\alpha}.
$$

The copied multiplier uses the slow chart coordinates and is independent of its fast variable. The common fast section is even, and the original gates and spectral cutoffs are scalar. Hence

$$
C'_\alpha\Gamma=\Gamma\widetilde C_\alpha,
\qquad [\widetilde C_\alpha,\Gamma^*\Gamma]=0.
$$

For the actual copied discard $d=(I-\Gamma^*\Gamma)Vu$, this gives the exact identity

$$
\boxed{
(M_\alpha-\overline C_\alpha)u
=-V^*\widetilde C_\alpha d.
}
\tag{37}
$$

The established copied-discard estimate now yields

$$
\|\Omega^{3/2}(M_\alpha-\overline C_\alpha)u\|
\le\sqrt\kappa\,D_NM.
\tag{38}
$$

In the diagonal form (35), replacing $M_\alpha$ by $\overline C_\alpha$ costs at most
$2\sqrt\kappa R^{-3/2}D_NM\|T_\alpha u\|$. No derivative of the discard is needed, and the Gram operator is not replaced by the identity.

Finally, the scalar-frame polarization has an exact first-derivative identity. With
$L_{j,\alpha}=[T_\alpha,a_j]=-ic_\alpha(da_j)$,

$$
\boxed{
\sum_j\mathfrak a_{\widetilde C_{j,\alpha}}[a_ju,a_jv]
-\mathfrak a_{\overline C_\alpha}[u,v]
=\left\langle u,
\sum_j a_j[\widetilde C_{j,\alpha},L_{j,\alpha}]v
\right\rangle.
}
\tag{39}
$$

Expanding $T_\alpha(a_ju)$ proves (39); neither an angular Hessian nor a derivative of $\widetilde C_j$ is taken. Its multiplication remainder satisfies

$$
\left\|\sum_j a_j[\widetilde C_{j,\alpha},L_{j,\alpha}]\right\|
\le2\kappa
\left\|\left(\sum_j|da_j|^2\right)^{1/2}\right\|_\infty.
\tag{40}
$$

This is controlled by the original quadratic partition budget without a chart-count factor. For the original angular partition alone, set $a_j=\chi_j$ and apply the polarized form to the common physical coefficient $\rho u$.

Equations (34)--(40) compare a linear normalized free velocity with a physical principal multiplier through the actual refinement. They retain the original roots, gates, collars, and explicit copied discard. They do not yet provide the quadratic estimate required for (33).

The new proved statements are the actual free-graph comparison (23), the favorable radial estimate (29), its comparison to the actual stopped energy (31), and the linear free-velocity pullback (35)--(40). A controlled estimate for (33), and for the retained diagonal descendant current, remains necessary before concluding that the full $\mathcal J_{\rm desc}$ in the limit note is small or favorable.
