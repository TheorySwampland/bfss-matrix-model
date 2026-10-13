# Domain of the actual angular current

The thirty-eighth-batch [local sixteen-charge factorization](stopped-angular-factor.md) cancels the interacting potential in a stopped directional symbol. It retains a cubic coefficient-derivative remainder, actual bare/suffix transport and descendant-free derivative components, so it does not yet bound the signed current defined here. Original first-cut label grouping is recorded only with its explicit off-diagonal kernel defect.

## Result and scope

The second-derivative and supported bare-row obligations in [Angular remainder in the actual descendant current](stopped-angular-current.md) can be discharged for the original dyadic partition. Its angular commutator row belongs to the full canonical charge domain. Applying the actual bare fast map and its actual suffix to this row produces a charge error with one total-radius weight and an inverse-floor gain. The position defect, the copied discard, and all source terms in the angular Ward identity are consequently perturbative at a polynomial floor.

The resulting identity is

$$
\boxed{
\mathcal J_{{\rm ang},k}
=-\frac q{16\kappa}\sum_\alpha
\lim_{A\to\infty}\operatorname{Im}\sum_j
\langle P_j[H,\chi_j]w_A\Gamma_\alpha,
C^{\rm stop}_{\alpha,j}P_j\chi_jw_A\rangle
+\mathcal R_{k,N},
\qquad
|\mathcal R_{k,N}|\le\frac{qP_N}{R}M^2.
}
\tag{1}
$$

Here $w_A$ is a common physical radial truncation of $w=\rho u$, all $P_j=H_j\Gamma_j$ are the original supported bare rows, and $P_N$ is polynomial in $N$ and $\delta^{-1}$. The limit in (1) exists and is independent of the common truncation profile. No positive radius moment of the coefficient is assumed. Formula (1) extends the compact-core identity; it does not assert absolute integrability of the displayed untruncated stopped-position pairing.

The stopped-position term itself is not proved perturbative or bounded by stopped canonical energy. The available direct estimate has the nonvanishing coefficient $C\delta^{-1}N^3$ after summing insertions. Thus this batch removes the angular domain and defect errors but leaves a signed stopped-position form as the substantive current obstruction. The favorable radial square and its stopped/spectator energy costs, and the perturbative local diagonal from the preceding batch, retain their stated scope.

This is a thirty-seventh-batch derivation. The entry was reread in full. Only this new note is changed. The partition is precisely [Ordered root partition](root-partition.md), with the dyadic factors in [Spectral tree localization](tree-localization.md); no replacement partition is used. The other inputs are the established collision Hardy inequality, common-band tube estimates, actual source/discard theorem, and actual weighted suffix theorem cited below.

## Original dyadic second derivative

Let $n\le N$ be the selected child rank, $x=(X_1,\ldots,X_9)$, $r=|x|$, and $s=r/(16n^{3/2})$. Write

$$
\chi_{e,\boldsymbol m}
=\omega_e\prod_{i=1}^{n-1}u_{m_i}(g_{e,i}/s),
\qquad
g_{e,i}=\lambda_{i+1}(X_e)-\lambda_i(X_e).
\tag{2}
$$

Every original multi-index remains in the sum. Selecting its first noncollision boundary determines the binary chart but does not change its scalar multiplier.

Put $v_i=(u_m(g_{e,i}/s))_m$. The one-variable construction gives $\|v_i\|=1$. In addition to its recorded first derivative, its fixed smooth logarithmic profile gives

$$
\sum_m|u_m''(t)|^2\le C\mathbf1_{\{t>1\}}t^{-4}.
\tag{3}
$$

Indeed, at most two entries vary on a dyadic interval, and each first or second derivative of their logarithmic arguments contributes respectively $t^{-1}$ or $t^{-2}$. Flatness at the interval endpoints extends (3) there.

All tensor norms below are Hilbert--Schmidt norms over physical Cartesian derivative indices and the complete label space. On the simple-spectrum locus, set

$$
\Lambda(x)
=\sum_{e=1}^9\sum_{a<b}
\frac1{(\lambda_b(X_e)-\lambda_a(X_e))^2}.
\tag{4}
$$

The eigenvalue derivative formula in a Hermitian eigenbasis yields

$$
|D^2\lambda_a(X_e)|^2
\le C\sum_{b\ne a}|\lambda_b-\lambda_a|^{-2},
\qquad
\sum_i|D^2g_{e,i}|^2
\le C\sum_{a<b}|\lambda_b-\lambda_a|^{-2}.
\tag{5}
$$

This follows directly from
$D^2\lambda_a[V,W]=2\operatorname{Re}\sum_{b\ne a}V_{ab}W_{ba}/(\lambda_a-\lambda_b)$; restriction to trace-zero variations only decreases the tensor norm. Differentiating $g/s$, using (3), $g>s$ on every differentiated factor, and $|D^2\log r|\le Cn/r^2$, proves

$$
\begin{aligned}
\sum_i\|Dv_i\|^2&\le Cn^4r^{-2},\\
\sum_i\|D^2v_i\|^2
&\le Cn^7r^{-4}
+Cn^3r^{-2}\sum_{a<b}|\lambda_b(X_e)-\lambda_a(X_e)|^{-2}.
\end{aligned}
\tag{6}
$$

For the tensor product $U_e=\bigotimes_i v_i$, the triangle inequality and Cauchy--Schwarz give the deliberately conservative estimate

$$
\|D^2U_e\|^2
\le Cn\sum_i\|D^2v_i\|^2
+Cn^2\left(\sum_i\|Dv_i\|^2\right)^2.
\tag{7}
$$

This is a tensor-space estimate, not a sum over the number of multi-indices. The axis multipliers satisfy $|D\omega_e|\le C/r$ and $|D^2\omega_e|\le Cn/r^2$ on their original support. Equations (6)--(7) therefore prove

$$
\boxed{
\sum_j|D^2\chi_j|^2
\le C\left(\frac{N^{10}}{r^4}
+\frac{N^4}{r^2}\Lambda(x)\right),
\qquad
\sum_j|D\chi_j|^2\le\frac{CN^4}{r^2}.
}
\tag{8}
$$

The first inequality is not a uniform pointwise Hessian bound. It retains the inverse gaps at uncut collisions.

The tensors in (8) are also weak second derivatives. One can remove small collision tubes when integrating the simple-spectrum formula by parts. On a compact set, Weyl's squared Vandermonde density makes the volume of a pair-gap tube of width $\epsilon$ of order $\epsilon^3$; the bounded first derivatives make its boundary-cutoff error tend to zero. Formula (5), or the Hardy estimate below applied to a compact scalar test, gives local square integrability of the remaining tensors. Thus there is no additional distribution supported on the collision set. The argument is local on $r>0$ and then applies to the exterior multipliers, which vanish near $r=0$.

## Full canonical graph estimate

Let $u$ belong to the complete canonical form domain at the actual insertion. This includes the chosen physical child and every interacting or free spectator. Set

$$
\omega^2=R^2+r^2+|s_{\rm sp}|^2,
\qquad
R_c^2=R^2+\delta^2|s_{\rm sp}|^2,
\qquad
\rho=\rho_1(r/R_c),\qquad w=\rho u.
\tag{9}
$$

On the support of $\rho$ or its derivatives, $r\ge c\delta\omega$. The original radial profile gives
$|d\rho|\le C\delta^{-1}\omega^{-1}$ and
$|d(\rho/r)|\le C\delta^{-2}\omega^{-2}$.

Write $E=E_{\rm can}[u]$ and $M_u=\|u\|$. Applying the complete canonical charge to $\omega^{-p}u$, and using the canonical Yukawa bound $Y\ge-CN^{3/2}\omega$, gives, for $p=1/2,1$,

$$
\boxed{
\|\omega^{-p}\nabla u\|^2
\le C\left[R^{-2p}E
+\left(N^{3/2}R^{1-2p}+R^{-2p-2}\right)M_u^2\right].
}
\tag{10}
$$

Only the negatively weighted gradient is estimated here. The scalar charge commutator is bounded by $C\omega^{-p-1}$, and the quartic potential is nonnegative. In particular, (10) is not a free-gradient estimate for an interacting child.

Use the collision Hardy inequality (23) of the angular-current note for each gap and for the weighted vector $av$:

$$
\left\|\frac{av}{\lambda_b(X_e)-\lambda_a(X_e)}\right\|^2
\le2\|\nabla_{X_e}(av)\|^2.
\tag{11}
$$

For the unweighted second-derivative row in (8), take $av=\rho u/r$. For its weight-$1/2$ version take $av=\omega^{1/2}\rho u/r$. Sum the at most $9N^2/2$ pair-gap terms and retain the derivatives of these scalar weights. Equation (10) then controls every term. Taking the trace of a Hessian costs at most the square root of the selected Cartesian dimension, $3N$.

Define

$$
\begin{aligned}
\mathfrak b_R(u)^2
&=R^{-2}E+(N^{3/2}R^{-1}+R^{-4})M_u^2,\\
\mathfrak a_R(u)^2
&=R^{-1}E+(N^{3/2}+R^{-3})M_u^2,\\
A_N&=C\delta^{-1}N^2,
\qquad K_N=C\delta^{-2}N^6.
\end{aligned}
\tag{12}
$$

Increasing the universal constants, (8)--(11) prove

$$
\boxed{
\begin{aligned}
\|([H,\chi_j]w)_j\|_{\ell^2}&\le K_N\mathfrak b_R(u),\\
\|(\omega^{1/2}[H,\chi_j]w)_j\|_{\ell^2}
&\le K_N\mathfrak a_R(u).
\end{aligned}
}
\tag{13}
$$

Here the exact full physical commutator is
$[H,\chi_j]=-\kappa(2\nabla\chi_j\cdot\nabla+\Delta\chi_j)$.
The derivative of $w$ includes the actual moving-floor derivative in (9).

For each charge direction, let

$$
L_{\alpha,j}=[T_\alpha,\chi_j]=-ic_\alpha(d\chi_j),
\qquad v_{\alpha,j}=L_{\alpha,j}w.
\tag{14}
$$

Gauge invariance makes these physical vectors. The charge-by-charge identity
$T_\alpha L_{\alpha,j}+L_{\alpha,j}T_\alpha=[H,\chi_j]$
and (13) imply

$$
\boxed{
\begin{aligned}
\|(\omega v_{\alpha,j})_j\|&\le A_NM_u,\\
\left(\sum_jE_{\rm can}[v_{\alpha,j}]\right)^{1/2}
&\le C K_N\mathfrak b_R(u).
\end{aligned}
}
\tag{15}
$$

The first term $L_{\alpha,j}T_\alpha w$ costs only $CN^2R^{-1}\|T_\alpha w\|$; the radial product rule controls $T_\alpha w$. The second term is (13). Since the physical canonical forms equal the square of each charge, this proves the full form assertion, not only a graph statement for a formal free part.

Start with compact physical core vectors, use (8) and (11) across collisions, and then approximate $u$ in the complete canonical form norm. Equations (13)--(15) and closedness of the direct-sum charges give the stated domain inclusion. All constants are uniform over the original labels. No division by $\chi_j$ is used.

For the actual prefix, $E^{1/2}\le C_{b_*}qM$ and $M_u\le M$. In particular,

$$
\|(v_{\alpha,j})_j\|\le A_NR^{-1}M,
\qquad
\left(\sum_jE_{\rm can}[v_{\alpha,j}]\right)^{1/2}
\le P_NR^{-1/2}M.
\tag{16}
$$

## Supported bare-row comparison

The necessary bare-row estimate is local to the actual supported row. Let $v=(v_j)$ consist of physical canonical form vectors supported in the closure of the original sets $\{\rho\,d\chi_j\ne0\}$. Put

$$
V^2=\sum_j\|v_j\|^2,
\qquad Q^2=\sum_jE_{\rm can}[v_j].
\tag{17}
$$

With the original gated extraction $\Gamma_j$ and the original later analysis $H_j$, set

$$
P_j=H_j\Gamma_j,
\qquad E_{\alpha,j}=T'_{\alpha,j}P_j-P_jT_\alpha.
\tag{18}
$$

Then, above the existing all-form floor,

$$
\boxed{
\|(\Omega E_{\alpha,j}v_j)_j\|_{\rm rms}
\le B_N(R^{-1/2}Q+V),
}
\tag{19}
$$

where $B_N$ is polynomial in $N,\delta^{-1}$. The norm includes the original label direct sum and the normalized charge average. The proof does not assign the assembled scalar analysis estimate to an unrestricted bare map.

To obtain (19), on the support of $\zeta_jv_j$ the original chart has $B_j\ge R_c/2$ and selected cross gap at least $B_j/(16n^{3/2})$. Derivatives of $\chi_j$ have the same closed support as its original branch; smooth flatness at a zero boundary introduces no larger support. Thus the auxiliary collar is on its plateau, and both its child and spectator derivatives annihilate these inputs. Full-charge localization at the fast gate gives

$$
\sum_jE_{\rm can}[\zeta_jv_j]
\le2Q^2+CN^3V^2.
\tag{20}
$$

The common-band tube coercivity (33), complement/transition estimate (35), slow graph estimate (37), and complement derivative/potential estimate (38) of [Smooth common fast band](common-fast-band.md) now apply componentwise. Its intrinsic charge row (50)--(51) has the $B^{3/2}$ weight, with a polynomial multiple of $Q+V$. The Gaussian gate source uses the third-moment version of the estimate following (27) in [Common frame connection](common-frame-connection.md). These estimates include the full fast charge and missing-momentum symbol. The exact local diagonal can either be retained in this weighted estimate or bounded separately by $\|\Omega W\|V\le P_NV$.

Since $B_j\ge c\delta\Omega$ on this support, these bounds imply

$$
\|\Omega_1(T_1\Gamma-\Gamma T)v\|
\le P_N(R^{-1/2}Q+V),
\qquad
E_{\rm can}[\Gamma v]^{1/2}\le P_N(Q+V).
\tag{21}
$$

For the suffix use the actual identity

$$
E_P=(T'H-HT_1)\Gamma+H(T_1\Gamma-\Gamma T).
\tag{22}
$$

The all-form weighted suffix estimate (34)--(35) of [Adaptive physical forest frame](adaptive-forest-frame.md) applies on each of these actual canonical products. Its error relative to the corrected charge has weight $3/2$. Passing to the canonical charge adds its retained geometric correction, whose weight-one operator norm is polynomial: the factorization used there in (23), at exponent zero, gives $\|\Omega K_H\|\le P_N$. The local diagonal is already included in the all-form suffix error. Consequently the first term of (22) has the bound in (19); weighted analysis contractivity gives the same bound for its second term. No label-count factor appears at either step.

Finite supported physical-core rows give (19) first. The local tube estimates also prove ordinary graph inclusion for $\Gamma$, and the established suffix graph theorem proves it for $H$. Closedness extends (19) to supported canonical form rows. Applying this to the actual row (14), whose domain was established in (15), gives the previously missing estimate

$$
\boxed{
\|(\Omega E_{\alpha,j}L_{\alpha,j}w)_j\|_{\rm rms}
\le P_NR^{-1}M.
}
\tag{23}
$$

## Actual position and discard defect

Retain the definitions from the angular Ward identity:

$$
\eta_j=P_j\chi_jw,
\qquad
d_j=(I-P_j^*P_j)\chi_jw,
\qquad
R_{\alpha,j}=P_jC_{x,\alpha}
-(C^{\rm stop}_{\alpha,j}+C^{\rm free}_{\alpha,j})P_j.
\tag{24}
$$

The discard splits exactly as

$$
d_j=(I-\Gamma_j^*\Gamma_j)\chi_j\rho u
+\Gamma_j^*(I-H_j^*H_j)\Gamma_j\chi_j\rho u.
\tag{25}
$$

The first term is the original exterior copied discard from the actual forced-child operation on $u$. The forced theorem is not reapplied to the new vector $w$. The second term uses the actual suffix discard and the gated weighted synthesis bound. The established three-halves discard therefore gives

$$
\|(\omega^{3/2}d_j)_j\|\le D_NM,
\qquad
\|(\omega^{-1/2}C_{x,\alpha}d_j)_j\|
\le CD_NR^{-1}M.
\tag{26}
$$

For the position defect, the exact split at one marked extraction is $C_{x,\rm old}=C_{x,\rm new}+c_\alpha(t)$. The even fast section intertwines the surviving Clifford position exactly. Its remaining contraction has norm bounded by the Gaussian moment
$\||t|J\|\le CN^{5/2}B^{-1/2}$, as in (18), (21) of [Actual transport of the stopped radial current](stopped-fast-transport.md). Cores and operations outside the marked ancestor contribute zero. Telescoping over at most $N$ actual contractions proves

$$
\sup_j\|R_{\alpha,j}\|\le Z_NR^{-1/2},
\tag{27}
$$

with polynomial $Z_N$. This estimate does not set the fast-position contraction to zero by parity.

Combining (13), (26), and (27), for the actual prefix, gives

$$
\boxed{
\left|\operatorname{Im}\sum_j
\langle[H,\chi_j]w\Gamma_\alpha,
C_{x,\alpha}d_j+R_{\alpha,j}^*\eta_j\rangle\right|
\le P_NR^{-1}M^2.
}
\tag{28}
$$

The first pairing uses weights $1/2$ and $-1/2$; the second uses the unweighted estimate. Both are ordinary continuous pairings on the actual coefficient.

## Source term and extension of the Ward identity

Set $\lambda_{\alpha,j}=P_jL_{\alpha,j}w$ and write the complete canonical sources as

$$
T_\alpha w=qw\Gamma_\alpha+g_\alpha,
\qquad
T'_{\alpha,j}\eta_j=q\eta_j\Gamma_\alpha+g'_{\alpha,j}.
\tag{29}
$$

The first source is exactly $g_\alpha=\rho g_{u,\alpha}+[T_\alpha,\rho]u$. The second is the restriction of the actual terminal canonical source to these original exterior descendants. Thus

$$
\|g\|_{\rm rms}+\|(g'_j)_j\|_{\rm rms}
\le G_NR^{-1}M,
\qquad G_N\le C(L_N+S_N+\delta^{-1}),
\tag{30}
$$

above the existing floor. All input sources in (30) are supported in the original exterior set when multiplied by $L_{\alpha,j}$.

Weighted contraction, (15), (23), and $|C^{\rm free}_{\alpha,j}|\le C\Omega$ bound the three nonprincipal terms in the Ward identity (18) of the angular-current note:

$$
\begin{aligned}
|\langle E_{\alpha,j}L_{\alpha,j}w\Gamma_\alpha,
C^{\rm free}_{\alpha,j}\eta_j\rangle|_{\rm summed}
&\le P_NR^{-1}M^2,\\
|\langle P_jL_{\alpha,j}g_\alpha\Gamma_\alpha,
C^{\rm free}_{\alpha,j}\eta_j\rangle|_{\rm summed}
&\le CA_NG_NR^{-1}M^2,\\
|\langle\lambda_{\alpha,j}\Gamma_\alpha,
C^{\rm free}_{\alpha,j}g'_{\alpha,j}\rangle|_{\rm summed}
&\le CA_NG_NR^{-1}M^2.
\end{aligned}
\tag{31}
$$

In the last two lines, the bounded quantity is the weight-one first-derivative row, not a position moment of the source or coefficient.

For the extension, choose a fixed smooth scalar cutoff $\theta$ equal to one near zero, and set $w_A=\theta(\omega/A)w$. The scalar is common to every original label. Its charge commutator tends to zero in norm. Since $\chi_j$ is homogeneous in the selected child and independent of the spectators,

$$
\nabla\chi_j\cdot\nabla\omega=0,
\qquad
[H,\chi_j]w_A=\theta(\omega/A)[H,\chi_j]w.
\tag{32}
$$

Equations (13), (15), and (19) therefore pass to the limit in all charge/source terms. The weight-one free derivative of the output converges by its canonical graph estimate. This proves convergence of the left side of the Ward identity to the already defined actual angular current.

For completeness, the discard under this common truncation converges in the weight used in (26). Each gated analysis kernel loses at most $4N$ in squared total radius. Commuting $\theta(\omega/A)$ through $P_j^*P_j$ therefore costs at most $CN A^{-1/2}$ in weight $3/2$ on the shell $\omega\asymp A$. The matching scalar row has norm at most $M$. Together with dominated convergence of $\theta(\omega/A)d_j$, this proves weighted convergence of the truncated discards. The position defect converges by (27). Thus (28) passes to the limit as well.

At every finite $A$, the scalar identity $\sum_j\chi_j[H,\chi_j]=\kappa\sum_j|d\chi_j|^2$ cancels the common physical position in the imaginary sum. Combining that identity with (28)--(32) proves (1), including existence and profile independence of its stopped-position limit. One may first approximate at fixed $A$ by compact physical cores; the second-derivative and supported-row bounds justify this without excluding internal collisions.

## Polynomial floor and remaining energy coefficient

A possible common polynomial in (1) is obtained by enlarging

$$
P_N=C_{b_*}\left[
B_NK_N(1+N^{3/4})
+A_NG_N
+K_N(1+N^{3/4})(D_N+Z_N)
\right].
\tag{33}
$$

Every quantity on the right is an established polynomial rank budget or the explicit second-derivative constant in (12). Hence, on the original massive band $q^2\ge a_*/(2N)$, summing at most $N$ insertions gives

$$
\sum_k|\mathcal R_{k,N}|
\le\frac{NP_N}{qR}\,q^2M^2
\le\frac{C_{a_*}N^{3/2}P_N}{R}\,q^2M^2.
\tag{34}
$$

The floor $R\ge C_{a_*}\epsilon^{-1}N^{3/2}P_N$, together with the previous floors, makes every newly isolated error at most $\epsilon q^2M^2$. No optimized exponent is claimed.

There is a finite direct bound on the actual angular current, requiring no new second derivative:

$$
|\mathcal J_{{\rm ang},k}|
\le CqA_NM\left(E_{{\rm free},v(k)}^{1/2}+\frac NR M\right).
\tag{35}
$$

This follows from the original free-dilation pairing and $\|\Omega\lambda\|\le A_NM$. Consequently

$$
\boxed{
\left|\sum_k\mathcal J_{{\rm ang},k}\right|
\le C_{b_*}\delta^{-1}N^3q^2M^2
+Cq\delta^{-1}N^4R^{-1}M^2.
}
\tag{36}
$$

The first coefficient in (36) is not small at a larger floor. With the original $\delta=(8\sqrt N)^{-1}$ it is $CN^{7/2}$. Equation (1) supplies the same finite bound for its signed stopped-position form, up to (34), but does not replace that coefficient by a multiple of $E_{\rm stop}$ or yield a favorable sign.

In particular, estimating the remaining stopped-position term through an unweighted interacting gradient would exceed (10), and estimating its two untruncated factors separately would require an unproved positive radius moment. The next analytic target is a charge redistribution or a cancellation of that signed stopped-position form on the compatible physical coefficient range. The full angular contribution, and therefore the original finite-mass point-spectrum question, remain unresolved.
