# Actual source reduction in the quadratic slice

The complete slow-metric source is controlled below mass order on the actual canonical window, including its unprojected moving vacuum and its symmetric ordering. The bounded leading even source has a separate directional identity with the complete slow fermion coefficient space retained. These statements keep the original actual complementary charge and its minimal domain.

## Result and scope

Retain the actual density-flattened, graph-rotated selected charge \(D\), its selected vacuum lift \(Jf=\Omega'f\), \(P=JJ^*\), and \(Q=1-P\). All full Gauss terms remain in \(D\). Write

\[
h\asymp N^{-2},\qquad s\asymp N^{1/2},\qquad
\varepsilon=h/s\asymp N^{-5/2},\qquad \lambda=hs\asymp N^{-3/2}.
\]

Let \(\mathcal B_{\rm met}f\) denote the complementary source of the actual quadratic slow metric, including its first-order action on \(Jf\), its required symmetric ordering, and the higher-normal slow metric \(M_{\ge4}\). The calculation below proves, for ordinary physical canonical slow \(f\),

\[
\boxed{\|\mathcal B_{\rm met}f\|^2
\le C\left(N^{-3}q_s[f]+N^{-7/2}\|f\|^2\right).}
\tag{1}
\]

The \(N^{-3}\) coefficient of \(q_s\) comes from the fixed-rank and relative-center principal derivative. The argument does not replace it by \(N^{-7/2}\) for unrestricted \(f\).

For the actual growing canonical window, let

\[
S=D_{s,v},\quad E_\Lambda=1_{[-\Lambda,\Lambda]}(S),\quad
\Lambda=L_N\sqrt h,\quad L_N=N^\zeta,\quad 0<\zeta<1/24,
\]

and use the fixed invariant buffered slow cutoff \(\chi\) of batch 54, with \(|\nabla\chi|\le C\). Then

\[
\boxed{\delta_{\rm met}:=\|\mathcal B_{\rm met}\chi E_\Lambda\|
\le CN^{-7/4}.}
\tag{2}
\]

In particular, the metric differential source can be separated from the leading even finite-degree zeroth-order source. This is a source-column statement derived below, independently of the bound for the actual complementary vector.

## Principal column in the ambient Hermite bank

Use the fixed ambient partial-isometry bank \(\mathcal H_b\) from batch 54 and its real quadratic coefficients \(M_\nu\):

\[
M_2(z)\Omega'=\mathcal H_b[M_\nu]_\nu,\qquad
B_a=[\theta_s(C_sM_\nu e_a)]_\nu.
\]

The actual source principal column is exactly

\[
\sum_a\theta_s(C_sM_2e_a)\Omega' p_af
=\mathcal H_b
\left[\sum_a\theta_s(C_sM_\nu e_a)p_af\right]_\nu,
\qquad p_a=-ih\partial_a.
\tag{3}
\]

This retains unrelated spinor-valued partial derivatives inside the actual bank column. The partial isometry is a contraction, and the coefficient is supported on its initial projection.

For bulk indices \(a\in B=\mathfrak{su}(\ell)^9\), the accepted batch-54 output estimate is

\[
\|T_B^*f\|^2\le CN^{-7/2}\bigl(K_B(f)+\|f\|^2\bigr),
\qquad T_B=\sum_{a\in B}B_ap_a.
\]

The column in (3) differs from \(T_B^*f\) by the explicit divergence column \(ih[d_\nu f]_\nu\), with
\(d_\nu=\theta_s(C_s\sum_{a\in B}(\partial_aM_\nu)e_a)\).
Its squared norm is at most

\[
Ch^2D_0^2\|f\|^2,\qquad D_0^2\le C\varepsilon^2N^5=O(1).
\]

Therefore the actual bulk principal source has

\[
\|\mathcal B^{\rm prin}_{2,B}f\|^2
\le CN^{-7/2}\bigl(K_B(f)+\|f\|^2\bigr).
\tag{4}
\]

The ordinary physical bulk form gives \(K_B(f)\le C(q_s[f]+\|f\|^2)\), because its bounded-radius Yukawa floor is \(\lambda\ell^{3/2}=O(1)\). No physical singlet condition on an arbitrary complementary fast vector is used.

Let \(I\) denote peeled-block and relative-center indices. Their number is \(O_K(1)\). The complete directional Wick estimate gives

\[
\|\mathcal B^{\rm prin}_{2,I}f\|^2
\le C\varepsilon^2N^2K_I(f)=CN^{-3}K_I(f).
\tag{5}
\]

For an ordinary physical canonical \(f\), block positivity and the fixed peeled rank yield

\[
K_I(f)\le C(q_s[f]+\lambda\|f\|^2),
\]

so (5) is bounded by

\[
CN^{-3}q_s[f]+CN^{-9/2}\|f\|^2.
\tag{6}
\]

Equations (4)–(6) are principal column estimates on \(Jf\), rather than a duality claim based on the actual-\(w\) row.

## Unprojected moving-vacuum source

Set \(q_a(z)=C_sM_2(z)e_a\), a real quadratic vector. If \(P_{\le2}\) is the Gaussian bosonic polynomial sector of degree at most two, with arbitrary additional fermion and slow-spinor coefficients, then

\[
\boxed{\|\theta_s(q_a)P_{\le2}\|^2\le C\mathbb E|q_a(z)|^2.}
\tag{7}
\]

To prove this, use the pointwise real Clifford identity
\(\theta_s(q)^*\theta_s(q)=|q|^2I/2\).
A scalar quadratic polynomial \(r\) acts from bosonic particle number at most two into particle number at most four with norm at most \(C\|r\|_{L^2(\Omega_B)}\). This follows from its constant, number-preserving, pair-creation, and pair-annihilation expressions; their norms on a fixed particle-number sector are controlled by the Euclidean and Hilbert–Schmidt coefficient norms. Applying this to each real component of \(q\), and summing after the Clifford identity, proves (7) without a color-dimension factor.

The complete intrinsic derivative \(\nabla_a^F\Omega'\) has bosonic degree zero or two. The complex Gaussian phase and actual linear shear retain that degree. The Slater derivative tensors a single particle-hole pair; its Berry scalar is also retained. Consequently (7) and Cauchy–Schwarz over \(a\) give the new unprojected estimate

\[
\begin{aligned}
\left\|h\sum_a\theta_s(q_a)(\nabla_a^F\Omega')f\right\|^2
&\le Ch^2
\left(\sum_a\mathbb E|M_2e_a|^2\right)
\left(\sum_a\|\nabla_a^F\Omega'\|^2\right)\|f\|^2\\
&\le Ch^2\varepsilon^2N^3N^2\|f\|^2
\le CN^{-4}\|f\|^2.
\end{aligned}
\tag{8}
\]

This is a multiplication estimate before projection by \(J^*\) or \(Q\). It includes the actual vacuum derivative, so it is not the already-proved projected-row inequality.

The intrinsic derivative here retains the graph-corrected shear. For reference, its induced ambient fast-position variation has the form

\[
W_\beta z
=-V\mathcal A_0^{-1}R_z\beta
+P_{\ker L}V\mathcal A_0^{-1}C\mathcal A_0^{-*}Z_z^*\beta,
\qquad C=LL^*.
\tag{9}
\]

Both terms are bounded maps times fixed rectangular Lie/Jordan contractions. In particular
\(\sum_a|W_{e_a}z|^2\le CN|z|^2\).
Keeping only the first term would omit the graph contribution. The bound (8) needs only the accepted complete derivative-column budget, so no further sharp estimate based on (9) is required.

## Formal-adjoint ordering

Write \(A_a=\theta_s(C_sM_2e_a)\). For the symmetric metric operator

\[
\mathscr M_2=\frac12\sum_a(A_ap_a^F+p_a^FA_a),
\qquad p_a^F=-ih\nabla_a^F,
\]

its action on \(Jf\) is the principal column plus

\[
-ih\sum_a\left[A_a\nabla_a^FJ+\tfrac12(\nabla_a^FA_a)J\right]f.
\tag{10}
\]

The exact identity \(A_aJ=\mathcal H_bB_a^*\) implies

\[
(\nabla_a^FA_a)J
=(\nabla_a^F\mathcal H_b)B_a^*
+\mathcal H_b(\partial_aB_a^*)
-A_a\nabla_a^FJ.
\tag{11}
\]

Thus the lower column in (10) is half the sum of the moving column in (8), the bank-motion column, and the bank-divergence column. The accepted all-direction bank bounds are

\[
\sum_a\|B_a\|^2\le C\varepsilon^2N^3,\qquad
\sum_a\|\nabla_a^F\mathcal H_b\|^2\le CN^2,\qquad
\left\|\sum_a\partial_aB_a^*\right\|^2\le C\varepsilon^2N^5.
\tag{12}
\]

The first two control the bank-motion column by Cauchy–Schwarz. The bulk divergence has the batch-54 bound. The finitely many peeled/center divergence terms obey the same upper bound by the fixed-direction operator derivatives and Gaussian fourth moment. Equations (8), (11), (12) therefore give

\[
\boxed{\|\text{complete metric ordering/moving lower column}\|^2
\le CN^{-4}\|f\|^2.}
\tag{13}
\]

This also controls the difference between left ordering and symmetric ordering. Actual full Gauss, half-density, and graph-Spin zero-order terms remain in the total charge and in its actual complementary operator; (13) only separates the ordering of the identified metric differential.

## Higher-normal slow metric

The accepted exact graph metric has

\[
A-I=M_2+M_{\ge4},\qquad
\|M_{\ge4}(z)\|\le C|z|^4,\qquad
\operatorname{rank}M_{\ge4}\le CN.
\]

The ordinary Clifford row identity, now used with its full coefficient Hilbert–Schmidt norm, gives a valid principal column bound even for unrelated partial spinors:

\[
\begin{aligned}
\|\mathcal B_{\ge4}^{\rm prin}f\|^2
&\le C\mathbb E\|M_{\ge4}\|_{\rm HS}^2 K_{\rm all}(f)\\
&\le C\varepsilon^4N^5K_{\rm all}(f)
\le CN^{-5}\bigl(q_s[f]+\|f\|^2\bigr).
\end{aligned}
\tag{14}
\]

For the moving vacuum, the pointwise row bound is \(CN|z|^8\). Fixed-degree Gaussian moment multiplication and the complete vacuum derivative budget give

\[
\|\mathcal B_{\ge4}^{\rm move}f\|^2
\le Ch^2\varepsilon^4N^7\|f\|^2
=O(N^{-7})\|f\|^2.
\tag{15}
\]

For ordering, the intrinsic first derivative of the actual analytic remainder satisfies
\(\|\nabla_\beta^FM_{\ge4}\|\le C|z|^4|\beta|\)
on the fixed enlarged collar. Even a coarse sum over \(O(N^2)\) slow indices gives
\(|\operatorname{div}^FM_{\ge4}|^2\le CN^4|z|^8\). Hence

\[
\|\mathcal B_{\ge4}^{\rm ord}f\|^2
\le Ch^2\varepsilon^4N^8\|f\|^2
=O(N^{-6})\|f\|^2.
\tag{16}
\]

No improvement of (15) or (16) is needed. The fixed enlarged collar and cut Gaussian from batch 53 add only exponentially small terms, also after these finite polynomial moments and derivatives. Equations (4), (6), (13)–(16), followed by the contraction \(Q\), prove (1).

## Physical canonical window

For \(f=\chi E_\Lambda g\), the invariant cutoff preserves physical Gauss. The ordinary physical selected-charge identity and Leibniz rule imply

\[
q_s[f]=\|S\chi E_\Lambda g\|^2
\le C(\Lambda^2+h^2)\|g\|^2,\qquad \|f\|\le C\|g\|.
\tag{17}
\]

Thus (1) yields

\[
\delta_{\rm met}^2
\le C\left(N^{-3}\Lambda^2+N^{-7/2}\right)
=C\left(N^{-5+2\zeta}+N^{-7/2}\right)
\le CN^{-7/2},
\]

which proves (2). The slow cutoff derivative is already included in (17). The cutoff coefficient extension of batch 54 can be used for the Hermite output estimate; it agrees with the actual coefficient on the support of \(f\).

The separated pieces have useful window scales:

\[
\begin{array}{c|c}
\text{source piece}&\text{norm on }\chi E_\Lambda\\ \hline
\text{bulk quadratic principal}&O(N^{-7/4})\\
\text{peeled/center quadratic principal}&O(N^{-3/2}\Lambda+N^{-9/4})\\
\text{quadratic moving/ordering}&O(N^{-2})\\
\text{higher-normal metric principal}&O(N^{-5/2})\\
\text{higher-normal metric lower term}&O(N^{-3}).
\end{array}
\tag{18}
\]

## Actual inverse and returned source

Keep the original actual closed complementary charge and row,

\[
C=QD|_{\mathcal F_Q},\qquad K=C^\dagger,\qquad
R=J^*D|_{\mathcal F_Q},\qquad \Pi=CK.
\]

The accepted actual-domain bounds are

\[
\|K\|\le\gamma^{-1},\quad
\gamma\asymp\sqrt\lambda\asymp N^{-3/4},\quad
\|RK\|\le\alpha_N,\quad
\alpha_N\le Cs^{-1/2}\asymp N^{-1/4}.
\tag{19}
\]

Set \(\mathcal N_{\rm met}=\mathcal B_{\rm met}\chi E_\Lambda\). Direct substitution of the new column bound gives

\[
\boxed{
\|K\mathcal N_{\rm met}\|\le CN^{-1},\qquad
\|CK\mathcal N_{\rm met}\|\le CN^{-7/4},\qquad
\|RK\mathcal N_{\rm met}\|\le CN^{-2}.
}
\tag{20}
\]

The inverse costs \(N^{3/4}\) in the correction norm. The actual returned row supplies a net additional factor \(N^{-1/4}\) on the source, rather than requiring a separate estimate of \(R\) on arbitrary vectors. The squared returned error is \(O(N^{-4})\).

The entire metric part of the actual source-linear series is

\[
X_{\rm met}
=-\sum_{n\ge0}K^{n+1}\mathcal N_{\rm met}S^n,\qquad
r=\Lambda/\gamma=O(N^{-1/4+\zeta})=o(1).
\]

It satisfies

\[
\|X_{\rm met}\|\le\frac{CN^{-1}}{1-r},\qquad
\|CX_{\rm met}\|\le\frac{CN^{-7/4}}{1-r},\qquad
\|RX_{\rm met}\|\le\frac{CN^{-2}}{1-r}.
\tag{21}
\]

The retained metric range defect is

\[
\mathcal E_{\rm met}=(1-\Pi)(\mathcal N_{\rm met}-X_{\rm met}S),
\qquad
\boxed{\|\mathcal E_{\rm met}\|\le\frac{CN^{-7/4}}{1-r}.}
\tag{22}
\]

Its square is already \(O(N^{-7/2})=o(N^{-10/3})\), without proving surjectivity or an additional cokernel decay statement. This only estimates the metric source's component of the range defect.

Equations (20)–(22) justify splitting the full source into
\(\mathcal N=\mathcal N_0+\mathcal N_{\rm met}+\mathcal N_{\rm rest}\)
while retaining the same actual \(C,K,R,\Pi\). Linearity then separates its series, return, and cokernel contribution. It does not justify deleting the metric charge from \(D\), replacing \(C\) by a different differential operator, or changing its native domain. Any Hodge or interior-reciprocity argument for the leading source is still an argument for this original actual operator.

If a window-compressed metric row appears on the other side of a return, it is the bounded adjoint of the actual metric column and has the same \(O(N^{-7/4})\) norm. For an ordinary leading source of norm \(O(\sqrt h)=O(N^{-1})\), the mixed return is at most
\(N^{-7/4}\gamma^{-1}N^{-1}=O(N^{-2})\).
This assertion keeps the window and cutoff on that adjoint side; it does not promote a bounded window row to an unrestricted differential row.

The actual full even source and its leading static Hodge term remain separate. The calculation here supplies a mass-compatible way to remove the metric differential source from that leading finite-degree zero-order calculation while preserving the actual inverse, range defect, and domain.

## Leading even finite source

The leading even source needs a separate estimate before a fixed canonical window can retain the extracted coefficient's norm. This section provides its complete directional source and a deliberately coarse zeroth-order remainder. It does not assert the finer centered remainder of the component-slice calculation.

Work first on the inherited compact physical core in a local graded tensor representation. A change of representation is absorbed in the original fast connection. Let the index $\mu$ range over the entire slow fermion coefficient space, including the directions outside $\operatorname{ran}C_s$. Write

$$
S=\sum_\mu\theta_\mu d_\mu,
\qquad d_\mu=-ih\mathsf D_\mu+v_\mu(b),
\qquad \mathsf D_\mu=\sum_a(C_s)_{\mu a}\partial_a,
\qquad \sum_\mu\mathsf D_\mu^2=\Delta_b.
\tag{23}
$$

The vector $v=sB_{s0}$ is the complete canonical slow curvature potential. The selected spinor and its frame label are fixed in these derivatives. The leading fast-even part of the actual normal expansion, before the metric and higher-normal remainder, has the form

$$
G_0=S+hV,\qquad V=\sum_\mu\theta_\mu V_\mu.
\tag{24}
$$

Each $V_\mu$ is an even quadratic fast operator, allowing quadratic differential operators as well as multipliers. It contains the intrinsic linear shear, the symmetric full Gauss/density coefficient, the quadratic curvature and the leading graph-Spin contribution. The latter includes the off-vacuum part of the graph commutator; its vanishing vacuum expectation does not remove the operator. The [complete projected-connection expansion](core-quadratic-projected-connection.md) fixes this ordering. The metric differential analyzed above and the higher-normal terms remain in the actual charge $D$ and in $C$ throughout.

Put

$$
\begin{gathered}
A_{00}=J^*G_0J=S+W_0,\qquad
n_\mu=Q(V_\mu J-i\mathsf D_\mu J),\\
B_0=QG_0J=h\sum_\mu\theta_\mu n_\mu,
\qquad \mathcal P_0=h\sum_\mu n_\mu d_\mu.
\end{gathered}
\tag{25}
$$

The normal coefficients in (25) act only in the fast fiber; they commute with the slow Clifford generators. Each $n_\mu$ is a centered pair-creation column for the actual phased Gaussian and Slater vacuum. Thus $B_0$ has total creation degree two, before the exponentially small cut correction. No individual $n_\mu$ is required to preserve physical Gauss. Their full contractions are equivariant operators on the original physical core.

The exact identity is

$$
\boxed{
QG_0Q B_0+B_0A_{00}=\mathcal P_0+\mathcal R_0,
}
\tag{26}
$$

where

$$
\begin{aligned}
\mathcal R_0={}&-\frac{h^2}{2}Q\Delta_bJ
-ih^2Q\sum_\mu V_\mu\mathsf D_\mu J\\
&-ih^2Q\sum_{\mu,\nu}\theta_\mu\theta_\nu
 (\mathsf D_\mu V_\nu)J
+h^2QV^2J.
\end{aligned}
\tag{27}
$$

For the algebra, $[d_\mu,d_\nu]$ is a slow multiplication operator and commutes with the even vacuum lift. Hence

$$
[S^2,J]
=-ih\sum_\mu(\mathsf D_\mu J)d_\mu
-\frac{h^2}{2}\Delta_bJ.
$$

Ordering $\{S,hV\}J$ gives
$h\sum_\mu V_\mu Jd_\mu-ih^2\sum_\mu V_\mu\mathsf D_\mu J-ih^2\sum_{\mu,\nu}\theta_\mu\theta_\nu(\mathsf D_\mu V_\nu)J$.
The identity $QG_0^2J=QG_0QB_0+B_0A_{00}$ then gives (26)–(27). In particular, all potential contributions $v_\mu\mathsf D_\mu J$ are retained. No separate slow Gauss equation is imposed on $Jf$, and no projection to $\operatorname{ran}C_s$ is made.

## Finite-fiber coefficient budget

Only fixed-gap, bounded-background, fixed-degree estimates are used in this section. They remain valid on a fixed small-curvature neighborhood; a cutoff of width $s^{-1}$ in curvature is not introduced.

Every coefficient of $n_\mu$ is a finite sum or a uniformly convergent integral of one-particle matrix words with one slow-color insertion. The same holds for the coefficients of $V_\mu$. The ambient formulas use the slice projection and gapped inverse, covariance and occupied-sign functions, so their derivatives do not differentiate an arbitrary moving eigenbasis. For a slow-color tuple $c$, the rectangular insertion obeys

$$
\|T(c)\|_{\rm HS}^2
\le C\left(\ell|c_A|^2+k|c_B|^2+N|c_0|^2\right).
\tag{28}
$$

Centering removes the scalar trace of the corresponding quadratic vacuum action. The fixed-degree Gaussian and Slater pair norms are controlled by the Hilbert–Schmidt norm in (28). Consequently the positive Gram estimate is

$$
\boxed{
\left\|\sum_\mu n_\mu z_\mu\right\|^2
\le C\sum_\mu w_\mu\|z_\mu\|^2,
\qquad w_\mu=\ell,k,N
}
\tag{29}
$$

on the peeled, bulk and relative-center components, with the fixed spin multiplicity understood. The inequality also holds for unrelated slow-spinor-valued $z_\mu$. It is a positive matrix inequality, not a scalar estimate applied separately to spinor components.

For completeness, the coarser second-order budget needed for (27) follows from the same matrix words. The rectangular color representation satisfies

$$
\left\|\sum_aT_aAT_a^*\right\|
+\left\|\sum_aT_a^*AT_a\right\|
\le CN\|A\|,\qquad
\left\|\sum_\mu\theta_\mu T_\mu\right\|\le C\sqrt N.
\tag{30}
$$

All spatial, spin and left/right copies occur a fixed number of times. Gapped resolvent formulas preserve these bounds when bounded factors are inserted. A summed second derivative therefore has one-particle operator norm $O(N)$ and Hilbert–Schmidt norm $O(N\sqrt m)$. A scalar trace can cost $O(Nm)$, which is still $O(N^2)$ because $m=O_K(N)$.

Write a vacuum derivative as its scalar phase plus its bosonic or fermionic creation pair. Its complete squared column sum is $O(Nm)=O(N^2)$. In the second derivative, differentiating a coefficient gives the preceding summed-second-derivative word; the product of two creation coefficients has norm at most the sum of their squared Hilbert–Schmidt norms. The scalar phase product and derivative cost at most $O(N^2)$ as well. This proves the first bound below without any assumption that the Gaussian phase or the Slater phase vanishes:

$$
\begin{gathered}
\|\Delta_bJ\|\le CN^2,\qquad
\sum_\mu\|\mathsf D_\mu J\|^2\le CN^2,\\
\sum_\mu\|V_\mu\Pi_{\le2}\|^2\le CN^2,
\qquad \|V\Pi_{\le r}\|\le C_rN\quad(r\text{ fixed}),\\
\left\|\sum_{\mu,\nu}\theta_\mu\theta_\nu
 (\mathsf D_\mu V_\nu)J\right\|\le CN^2.
\end{gathered}
\tag{31}
$$

Here $\Pi_{\le r}$ is the actual total creation-number sector. To see the fourth bound, the full slow-Clifford one-particle sum costs $\sqrt N$ by (30), and pair creation costs at most an additional $\sqrt m$; the scalar trace coefficient has norm at most $CN$. Number-preserving and annihilation pieces on fixed occupation satisfy the same upper bound. For the last bound, differentiation introduces a second insertion. The two ordered Clifford-color sums cost $CN$; reversing their order adds the Casimir contraction already bounded by (30). Its pair action costs at most $\sqrt m$, and its possible scalar trace at most $m$. Both are covered by $CN^2$. This keeps the operator order of the noncommuting coefficient words.

Cauchy–Schwarz using the second and third bounds in (31) controls the cross term $\sum V_\mu\mathsf D_\mu J$ by $CN^2$. The fixed-degree bound controls $V^2J$ by $CN^2$. Thus (27) gives the sufficient coarse result

$$
\boxed{\|\mathcal R_0\|\le Ch^2N^2+Ce^{-cN}\le Ch.}
\tag{32}
$$

This estimate is for the leading source identity (26). Passing from $QG_0Q$ to the full actual even operator retains the metric and higher-normal source terms separately. Equation (32) is not a claim that the complete remainder enjoys the stronger component estimate $O(\sqrt h\,\lambda)$.

## Physical directional source

For an ordinary physical canonical coefficient $f$ on the buffered bounded-radius region, the child forms and free-center form give

$$
\begin{aligned}
K_A(f)+s^2\|\kappa_Af\|^2
&\le C_K(q_A[f]+\lambda\|f\|^2),\\
K_B(f)+s^2\|\kappa_Bf\|^2
&\le C(q_B[f]+\lambda\ell^{3/2}\|f\|^2),\\
K_0(f)&\le Cq_0[f].
\end{aligned}
\tag{33}
$$

The negative Yukawa terms are bounded by the physical bounded-radius estimates; positivity is used only for the complete physical child forms. Since $k$ is bounded, $\lambda\ell^{3/2}=O(1)$ and $N\lambda=O(N^{-1/2})$, weighting the peeled and center terms by $O(N)$ and the bulk term by $O(1)$ yields

$$
\sum_\mu w_\mu\|d_\mu f\|^2
\le C\left(Nq_s[f]+\|f\|^2\right).
\tag{34}
$$

The kinetic/potential cross term in $d_\mu$ is included by Cauchy–Schwarz. Equations (29), (34) prove

$$
\boxed{
\|\mathcal P_0f\|\le Ch\left(\sqrt N\|Sf\|+\|f\|\right).
}
\tag{35}
$$

The full Gauss law is used in identifying the ordinary physical canonical form $q_s[f]=\|Sf\|^2$. Equation (35) does not apply that identification to a nonphysical fast-valued vector.

For the actual even inverse block with the accepted bound
$\|B_0^*H_e^{-1}\|\le C/(\sqrt h\,s)$, (32), (35) give the scales

$$
\|B_0^*H_e^{-1}\mathcal P_0f\|
\le C\sqrt h\|Sf\|+C\frac{\sqrt h}{s}\|f\|,
\qquad
\|B_0^*H_e^{-1}\mathcal R_0\|
\le C\frac{\sqrt h}{s}.
\tag{36}
$$

These are intermediate source bounds. The resulting squared additive floor is $h/s^2$, which is above the target $h^{5/3}$. The later [quadratic mass-coefficient construction](core-quadratic-mass-coefficient.md) combines them with the actual parity and projection equations before making a fixed canonical filter. Its sharper native static-return comparison is obtained by an actual triangular inverse identity. The further variable quadratic metric compressed between two excited-pair trial columns remains unproved; the complete filtered mass theorem is conditional on that estimate. The unconditional full quadratic canonical floor is $h/s^2$. Equation (32) is not strengthened without proof.

## Provenance

This is a fifty-fifth-batch direct derivation, pending independent review. The complete unit ENTRY was read. The accepted ambient Hermite-bank estimate, actual quadratic normal form, complete projected connection and physical child-potential bounds are used at their established scope. The source-column calculation was developed by the spinor-budget route and integrated here with the leading covariant-source calculation. No external source or numerical experiment was used for this note, and no unchanged argument received an additional independent audit.

## Fifty-sixth-batch continuation

The [finite-pair source calculation](core-quadratic-pair-source.md) now controls the actual excited-pair metric by a complete coefficient-row estimate of order $h$. This is the additional pair-to-pair estimate that the vacuum-source theorem above did not supply.
