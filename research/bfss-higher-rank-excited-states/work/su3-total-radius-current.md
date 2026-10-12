# SU(3) total-radius current

Date: 2026-10-12. Status: new weak charge-virial identity, linearly weighted charge-transport estimate, and conditional scalar moment. The full Hamiltonian neck additionally requires the inner complementary reconstruction and conversion in [aggregate weak virial](su3-aggregate-weak-virial.md); its error is bounded and summable, while $R^{-1/2}$ is the charge-transport rate. The proper-child bulk and global assembly are completed in [coupled escape current](su3-coupled-escape.md), giving the all-label SU(3) first moment on compact positive intervals. No global Mourre theorem or zero-uniform bound is asserted. These deductions have not been independently reviewed.

The actual input is [SU(3) continuous source map](su3-continuous-source-map.md), including the unrestricted five-half-power bulk source and three-half-power complement, and [regular chart graph comparison](regular-chart-graph-comparison.md). The distinction from the unresolved operator-norm target in [adapted channel obstruction](su3-adapted-channel-obstruction.md) is substantive: the current below is paired with the actual eigenstate and its charge partner before integration by parts. It is not a bounded commutator assertion on arbitrary spectral vectors.

## Weak charge identity

Fix one physical charge $Q=Q^*$, $Q^2=H_3$, and an eigenvector $H_3\psi=E\psi$, $E>0$. For one actual extraction $L$, write

$$
f=L\psi,\qquad f_1=LQ\psi,\qquad
F=Sf-f_1,\qquad F_1=Sf_1-Ef.
\tag{1}
$$

The two identities in (1) hold in the genuine slow charge domain. The source notation includes its actual cutoff terms. No normalized-charge denominator enters the formula. One can alternatively work on $Q\psi=\lambda\psi$, $\lambda=\pm\sqrt E$, so that $f_1=\lambda f$ and $F_1=\lambda F$.

Let $a$ be a symmetric first-order scalar multiplier with smooth compactly supported coefficient in a regular scalar slow chart. With the inner product antilinear in the first entry,

$$
\boxed{
2\operatorname{Re}\langle f_1,i[S,a]f\rangle
=2\operatorname{Re}i\left(
\langle F_1,af\rangle-\langle af_1,F\rangle
\right).
}
\tag{2}
$$

Indeed, move $S$ and $a$ separately in the left side and insert (1). The two remaining terms $E\langle f,af\rangle$ and $\langle af_1,f_1\rangle$ are real and disappear after multiplication by $i$ and taking the real part.

For the scalar free charge, $S^2=K_0=-\Delta_x/2$ on the eighteen mass-normalized Cartan coordinates. Define its Hamiltonian virial as a quadratic form:

$$
\mathfrak v_a[f]:=2\operatorname{Re}\langle Sf,i[S,a]f\rangle.
$$

Equation (2) becomes

$$
\boxed{
\mathfrak v_a[f]
=2\operatorname{Re}i\left(
\langle F_1,af\rangle-\langle af_1,F\rangle
\right)
+2\operatorname{Re}\langle F,i[S,a]f\rangle.
}
\tag{3}
$$

Every term in (2)–(3) uses at most one slow derivative of $f$ or $f_1$. In particular the apparent derivative $S F$ in the Hamiltonian source has not been estimated separately.

These are weak identities. A convenient justification uses

$$
a_\epsilon=(1+\epsilon K_0)^{-1}a(1+\epsilon K_0)^{-1}.
\tag{4}
$$

This bounded symmetric regularization maps into the free charge domain, commutes with $S$ in its resolvent factors, and permits every integration by parts above. The resolvents converge strongly in $H^1$, so $a_\epsilon f\to af$ and $a_\epsilon f_1\to af_1$ in $L^2$; the commutator forms converge as well. Thus (2)–(3) hold for the actual $H^1$ coefficients. No passage through their $H^2$ norm occurs.

There is also a useful physical block interpretation. Write $Q$ in retained/complementary blocks and use the conjugate multiplier $\operatorname{diag}(a,0)$. The off-diagonal terms in its weak Hamiltonian virial reduce, by adjunction, to pairings of $af_1$ with $Ug$ and of $Ug_1$ with $af$. The multiplier is moved away from the unknown complement. Likewise, if $T=A-S$ is the diagonal charge error, its contribution uses $Tf,Tf_1$ paired with $af,af_1$: symmetry moves $T$ before it can differentiate $af$. This is why an operator estimate on $R\partial g$ or on a second slow derivative is unnecessary for the present eigenstate pairing.

## Radius-weighted multiplier

On a fixed regular overlap, let

$$
\rho=(1+|x|^2)^{1/2},\qquad
w_N(\rho)=\frac{N\rho}{N+\rho},\qquad
v_N(x)=w_N(\rho)x,\qquad
 a_N=\tfrac12(v_N\cdot p+p\cdot v_N).
\tag{5}
$$

The coefficients satisfy, uniformly in $N$,

$$
|v_N|\le C\rho^2,\qquad |dv_N|\le C\rho,
\qquad |d^2v_N|\le C,
\qquad |\Delta\operatorname{div}v_N|\le C\rho^{-1}.
\tag{6}
$$

On $\rho\asymp R$, therefore,

$$
\|a_Nh_R\|\le CR^2\|h_R\|_{H^1},\qquad
\|i[S,a_N]h_R\|\le CR\|h_R\|_{H^1}.
\tag{7}
$$

Use an additional compact outer cutoff to justify (2) at first. For fixed $N$, its removal only costs a constant depending on $N$ times unweighted $H^1$ tails. The subsequent estimates are uniform in $N$. Neither $a_Nf\in L^2$ nor $f\in D(a_N)$ is assumed before these cutoff limits; the displayed pairings are their convergent weak limits.

Let $n_R$ denote the norm of the actual finite charge orbit in a bounded-overlap enlargement of the annulus. The physical eigenfunction localization identity and the regular scalar extraction give

$$
\|f_R\|_{H^1}+\|f_{1,R}\|_{H^1}\le C_{E_{\max}}n_R,
\qquad \sum_Rn_R^2\le C\|\psi\|^2.
\tag{8}
$$

The actual bulk source estimate gives a sequence $m_R$ with $\sum_Rm_R^2\le C\|\psi\|^2$ and $\|F_R^{\mathrm{bulk}}\|+\|F_{1,R}^{\mathrm{bulk}}\|\le R^{-5/2}m_R$. Equations (3), (7), and Cauchy–Schwarz show that adding the linear radius weight remains affordable:

$$
\sum_R\left|
\langle F_{1,R}^{\mathrm{bulk}},a_Nf_R\rangle
\right|
\le C\sum_RR^{-1/2}m_Rn_R
\le C\|\psi\|^2,
\tag{9}
$$

and the same conclusion holds for the other terms in (3). No pointwise comparison of the two sequences $m_R$ and $n_R$ is required. The term containing $i[S,a_N]$ is smaller, with an extra $R^{-1}$.

In the block formulation, $Ug$ has the same $5/2$ source weight by the actual complementary reconstruction. Thus (9) also bounds the weak off-block current. It does not replace the actual complement by its Schur minimizer.

## Cancellation of the linear neck

Let $\{\theta_j\}$ be a finite real conic squared partition on a fixed regular overlap,

$$
\sum_j\theta_j^2=1,\qquad
|d\theta_j|\le C/R,\qquad |d^2\theta_j|\le C/R^2.
\tag{10}
$$

Place all fully scalar extractions in one Jacobi-coordinate, half-density, and Clifford frame. Let $h_j$ and $h_{1,j}$ be these uncut coefficients, and $h_*,h_{1,*}$ a regular reference extraction. The actual graph comparison gives

$$
\begin{aligned}
\|e_{j,R}\|+\|e_{1,j,R}\|&\le CR^{-3/2}n_R,\\
\|h_{j,R}\|_{H^1}+\|h_{1,j,R}\|_{H^1}
+\|h_{*,R}\|_{H^1}+\|h_{1,*,R}\|_{H^1}&\le Cn_R,
\end{aligned}
\tag{11}
$$

where $e_j=h_j-h_*$ and $e_{1,j}=h_{1,j}-h_{1,*}$. The first line includes the original $R^{-2}q_3[u_R]^{1/2}$ error, using the actual eigenfunction localization bound. No small derivative of $e_j$ is asserted.

Put $c_j=[S,\theta_j]$. The leading partition sources of $f_j=\theta_jh_j$ are $c_jh_j$, with

$$
\sum_j\theta_jc_j=0,\qquad
\|c_j\|\le C/R,\qquad \|dc_j\|\le C/R^2.
\tag{12}
$$

Since $\theta_j$ is homogeneous of degree zero and $v_N$ is radial,

$$
[a_N,\theta_j]=0
\tag{13}
$$

on the conic part. For identical coefficients $h_j=h_*$ and $h_{1,j}=h_{1,*}$, the terms linear in $c_j$ on the right of the summed identity (2) cancel exactly by (12)–(13), before taking absolute values. In (3), its additional commutator term leaves only the familiar quadratic partition contribution, bounded by

$$
C\int\rho\sum_j|d\theta_j|^2|h_*|^2
\le C\sum_RR^{-1}n_R^2.
\tag{14}
$$

The physical principal-symbol difference is already part of the $5/2$ overlap source in the regular graph comparison note and is treated by (9).

The actual coefficient mismatch in (11) also fits the linear weight. For example,

$$
|\langle c_je_{1,j},a_Nh_*\rangle|
\le C R^{-1}R^{-3/2}R^2n_R^2
=CR^{-1/2}n_R^2.
\tag{15}
$$

The apparently problematic term with a derivative of the mismatch is not estimated by $\|a_Ne_j\|$. Instead,

$$
\langle c_jh_{1,*},a_Ne_j\rangle
=\langle a_N(c_jh_{1,*}),e_j\rangle,
\qquad
 a_N(c_jh)=c_ja_Nh+[a_N,c_j]h.
\tag{16}
$$

Here $[a_N,c_j]=-iv_N\cdot dc_j=O(1)$, while $c_ja_Nh=O(R)\|h\|_{H^1}$. Equations (11) and (16) therefore give the same $CR^{-1/2}n_R^2$ bound. Terms with two mismatches are bounded in the same way, using only their bounded $H^1$ norms and the small $L^2$ norm of one factor. Terms involving $i[S,a_N]$ have smaller coefficients and require no new derivative.

Consequently the entire actual weak neck error obeys

$$
\boxed{
|\mathcal N_{N,R}|\le CR^{-1/2}n_R^2,
\qquad
\sum_R|\mathcal N_{N,R}|\le C\|\psi\|^2,
}
\tag{17}
$$

uniformly in the linear-weight truncation $N$. The conclusion concerns the summed current in the common scalar output. It does not assert that the individual cutoff sources have a $5/2$ norm, or that each conic identification defect times dilation is compact.

The same mechanism works in the weighted energy identity used below. There the coefficient multiplying a mismatch has one fewer radius power, and the common quadratic partition term is again $O(R^{-1})n_R^2$.

## Positive scalar current

For $K_0=-\Delta_x/2$, the form in (3) has the exact expression

$$
\mathfrak v_{a_N}[f]
=\int (\nabla f)^*\,\operatorname{sym}(dv_N)\,\nabla f
-\frac14\int\Delta\operatorname{div}v_N\,|f|^2.
\tag{18}
$$

Because $w_N\ge0$ and $w_N'\ge0$,

$$
\operatorname{sym}(dv_N)
=w_NI+\frac{w_N'}\rho x\otimes x\ge w_NI.
$$

Thus

$$
\mathfrak v_{a_N}[f]
\ge\|w_N^{1/2}\nabla f\|^2-C\|f\|^2.
\tag{19}
$$

Suppose a full scalar coefficient, or a globally matched scalar weak equation, has the bulk and neck source estimates above. Equations (3), (9), and (17) then bound the left side of (19) uniformly in $N$.

The weak equation $(K_0-E)f=SF+F_1$, tested against $w_Nf$, gives

$$
\frac12\|w_N^{1/2}\nabla f\|^2-E\|w_N^{1/2}f\|^2
=\operatorname{Re}\left(\langle S(w_Nf),F\rangle
+\langle w_Nf,F_1\rangle\right)
+\frac14\int\Delta w_N|f|^2.
\tag{20}
$$

The bulk right side is uniformly bounded: $S(w_Nf)$ costs only $R\|f_R\|_{H^1}$, and the source has weight $5/2$. With a squared partition, the common linear terms cancel and its quadratic IMS error is $O(R^{-1})n_R^2$; (11) and integration by parts give the same conclusion for the actual mismatch. Therefore (19)–(20) imply

$$
E\|w_N^{1/2}f\|^2\le C_{E_{\max}}\|\psi\|^2.
\tag{21}
$$

Monotone convergence as $N\to\infty$ gives $\rho^{1/2}f\in L^2$. The constant in this particular positive-current argument has a factor depending on $E^{-1}$; no zero-uniform claim is made.

This proves that the linear neck and the absence of a retained $H^2$ estimate are not obstructions to the scalar weak-current step. The hypothesis of a full scalar or globally matched equation in this paragraph is essential: a regular cone cut off from an uncontrolled proper-child end has an additional boundary current. Equation (21) is not asserted for the entire SU(3) state on the basis of the neck calculation alone.

## Proper-child requirement

Inside a $2+1$ end the reference operator is $K=H_2+T_y$, not $K_0$ on eighteen free coordinates. Its ordinary dilation current contains

$$
i[K,a_B+a_y]
=2T_B+2T_y-4V_{4,B}-V_{F,B},
\tag{22}
$$

which has no required sign. The source and neck estimates above do not change that principal interior issue.

The natural replacement is the actual adapted SU(2) generator $A_2$ plus outer dilation, with the bounded-energy continuous child selected by smooth internal spectral functions. The SU(2) theorem supplies an unweighted compact-error Mourre estimate and a reduced LAP. A sufficient new input would be a compatible family of symmetric child multipliers $a_N^{(21)}$ and their weak virial forms $\mathfrak c_N$, with the following properties on actual bounded-energy continuous-child coefficients:

$$
\begin{gathered}
 a_N^{(21)}\text{ has the common scalar multiplier }a_N
\text{ on its fully scalar regular overlap},\\
\mathfrak c_N[f]
\ge c_{\mathcal I}\|w_N^{1/2}f\|^2
-C_{\mathcal I}\|f\|^2
-\mathcal E_N(f,F,F_1),\\
|\mathcal E_N(f,F,F_1)|\le C_{\mathcal I}\|\psi\|^2,
\qquad \mathcal I\Subset(0,\infty),
\end{gathered}
\tag{23}
$$

uniformly in $N$, after the already controlled point-child and closed high-energy pieces have been removed or retained as bounded errors. The errors in (23) must be stated as weak first-charge-form pairings, so that (2), (9), and (17) can actually be used. A theorem asserting only the boundedness of a weighted resolvent is not (23).

Two concrete operations are required in obtaining (23); they are now supplied by the time-average correction, weighted orbit identity, and filtered-neck calculation in [coupled escape current](su3-coupled-escape.md). Multiplying the adapted child current by the total radius introduces commutators of that radius with the internal Hamiltonian, its spectral localizers, and the fast projection. Also, the compact remainder in an unweighted child Mourre estimate becomes a term weighted by the unbounded outer radius after tensoring with the center. Compactness in the child variable alone does not bound that term by the unweighted norm. Energy-localized strict positivity or another explicit weak estimate must absorb it. Neither problem is resolved by assuming a slow $H^2$ norm for the unknown complement.

This note establishes the charge-transport part and the scalar mechanism. The complete Hamiltonian conversion additionally uses the inhomogeneous inner complementary estimate in [aggregate weak virial](su3-aggregate-weak-virial.md), giving a bounded summable full-neck error. The positive proper-child current, its spectral localization, and the assembly are completed in [coupled escape current](su3-coupled-escape.md). Together these prove the all-label SU(3) first moment and finite total point multiplicity on each compact positive energy interval, without a zero-uniform conclusion.
