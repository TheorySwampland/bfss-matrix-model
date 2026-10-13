# Squeeze current on the actual discarded frame

## Result and status

The normal Gaussian squeeze term in [Rank costs in the actual homogeneous current](homogeneous-current-rank.md) has an exact factorization on analyzed physical vectors through the actual complete discard. Fast fermion parity removes the retained contribution of the fast-odd scalar derivative. The remaining terms are an explicit commutator remainder and an overlap supported by the original fast gate. No partition multiplier is divided out, and no derivative of the discard is introduced.

The exact signed identities and the gate identity below are completed twenty-sixth-batch calculations. The twenty-seventh-batch [scalar-jet derivation](squeeze-scalar-jet.md) completes the previously provisional quantitative step: the inverse-fourth-power remainder has constant $Cn^9$, and the five-halves weighted discard row has constant $Cn^3$ at the established floor. The proof includes the label sum, axis denominator, moving spectator floor and both gated kernel endpoints.

The coefficient insertion in this note still does not establish a physical virial estimate or a point-spectrum exclusion theorem. A compressed connection has matching source terms, and its current cannot be credited separately from those terms. The existing moving-floor term and true-child ground terms remain present. The new quantitative derivation awaits independent review.

The [complete physical identity](physical-squeeze-current.md#exact-connection-invariance) proves that source/connection cancellation explicitly. The same scalar jets have a direct physical application in the [patched Gaussian observable](squeeze-kato-patch.md), whose remaining local chart current still needs control.

## Maps and conventions

Use the maps, moving floor, physical weight $\Omega$, coefficient weight $\omega$, and charge conventions of [the preceding note](homogeneous-current-rank.md#conventions-and-the-actual-maps). In particular,

$$
Vu=(a_ju)_j,\qquad V^*V=I,\qquad
L_\alpha=([Q_\alpha,a_j])_j,
\qquad
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*,
\tag{1}
$$

$$
F=\Gamma V,\qquad
K_\alpha=\Gamma\mathcal C_\alpha\Gamma^*,\qquad
\mathcal C_\alpha V=L_\alpha.
\tag{2}
$$

The scalar factors are real, so each component $L_{\alpha,j}$ is a skew-adjoint multiplication operator. Define

$$
\mathsf B=\Gamma^*\Gamma,\qquad
\mathsf D=(I-\mathsf B)V,\qquad
d=\mathsf Du,\qquad
\mathsf H=\Gamma^*\mathscr R.
\tag{3}
$$

Here $\mathscr R$ is the squeeze row from equation (23) of the preceding note. The notation $\mathsf B_j$ means a diagonal block of $\Gamma^*\Gamma$; the scalar $B_j$ still denotes the slow radius. The operator $\mathsf H$ is diagonal on the direct sum of physical chart copies, and its core block is zero.

In a single exterior slice, suppressing the exact unitary $U_j$ and writing $q_j=\vartheta_j\sigma_j$ and $s_j=A_{t_j}\chi_j^{\rm f}$,

$$
\mathsf H_j
=q_j^2\zeta_j|\chi_j^{\rm f}\rangle\langle s_j|\zeta_j,
\qquad
\mathsf B_j
=q_j^2\zeta_j|\chi_j^{\rm f}\rangle
\langle\chi_j^{\rm f}|\zeta_j.
\tag{4}
$$

All identities are first read on the common physical compact cores. The multipliers $L_{\alpha,j}$ use weak first derivatives of the actual scalar partition. The displayed integral-kernel commutators do not differentiate an input vector. The inner product is linear in its second argument.

## Actual fast parity

For a label with slicing axis $e$, the scalar multiplier has the actual form

$$
a_j
=\rho_1(r/R_c(z))\,
\omega_e(X)\prod_{\ell=1}^{n-1}
u_{k_\ell}\!\left(\frac{g_\ell(X_e)}{cr}\right).
\tag{5}
$$

The factors are those of [Ordered root partition](root-partition.md#axis-selection) and [Spectral tree localization](tree-localization.md#scalar-spectral-partition). In this slice $X_e=b_e$, while

$$
\|X_i\|^2=\|b_i\|^2+\|t_i\|^2.
\tag{6}
$$

Thus the entire fast dependence of $a_j$ is through the quadratic variables $w_i=\|t_i\|^2$. This includes the denominator in the axis partition, not only the total radius. The physical $X_e$ gradient is block diagonal. For $i\ne e$, the physical $X_i$ gradient is a scalar multiple of $X_i=b_i+t_i$. Applying the constant physical charge symbol therefore gives the exact decomposition

$$
L_{\alpha,j}=L_{s,\alpha,j}+L_{f,\alpha,j},
\tag{7}
$$

where $L_s$ contains the block-diagonal and spectator Clifford generators and has coefficients depending on $w$, whereas $L_f$ contains fast Clifford generators multiplied by components of $t$, with coefficients depending on $w$. In particular, $L_s$ preserves fast fermion parity and $L_f$ reverses it. This argument uses the physical scalar gradient directly and does not require differentiating the moving-slice charge coefficients.

Both $\chi_j^{\rm f}$ and $s_j=A_{t_j}\chi_j^{\rm f}$ have the same even fast fermion parity. The gates and scalar factors preserve that parity. Consequently

$$
\boxed{\mathsf H_jL_{f,\alpha,j}\mathsf B_j=0.}
\tag{8}
$$

For the core put $L_{f,\alpha,0}=0$ and $L_{s,\alpha,0}=L_{\alpha,0}$. Its $\mathsf H_0$ is zero, so these choices do not add a core squeeze term.

## Exact discard factorization

Define the following physical operators and rows:

$$
\begin{aligned}
\mathfrak E_\alpha
&=\sum_j\left(
[a_j,\mathsf H_j]L_{\alpha,j}
 +[\mathsf H_j,L_{s,\alpha,j}]a_j\right),\\
\mathsf M_{f,\alpha}
&=\operatorname{row}_j(\mathsf H_jL_{f,\alpha,j}),\\
\mathsf J_{d,\alpha}
&=-L_{s,\alpha}^*\mathsf H
 +\mathsf M_{f,\alpha}
 -F^*\mathscr R\mathcal C_\alpha,\\
\mathsf T_{g,\alpha}
&=-L_{s,\alpha}^*\Gamma^*
 (\mathscr R\Gamma^*)F,\\
\mathsf Z_\alpha
&=\mathfrak E_\alpha+\mathsf T_{g,\alpha}
 +\mathsf J_{d,\alpha}\mathsf D.
\end{aligned}
\tag{9}
$$

Let

$$
\mathcal E_{{\rm sq},\alpha}
=-\frac{3i}{2}
\left(\Gamma\mathcal C_\alpha\mathscr R^*
-\mathscr R\mathcal C_\alpha\Gamma^*\right)
\tag{10}
$$

be the squeeze term in the coefficient current. Then

$$
\boxed{
F^*\mathcal E_{{\rm sq},\alpha}F
=\frac{3i}{2}(\mathsf Z_\alpha-\mathsf Z_\alpha^*).
}
\tag{11}
$$

In particular, its actual signed quadratic insertion is

$$
\boxed{
\begin{aligned}
\langle Fu,\mathcal E_{{\rm sq},\alpha}Fu\rangle
=-3\operatorname{Im}\bigl[
&\langle u,\mathfrak E_\alpha u\rangle
 +\langle u,\mathsf T_{g,\alpha}u\rangle\\
&+\langle u,\mathsf J_{d,\alpha}d\rangle
\bigr].
\end{aligned}
}
\tag{12}
$$

For the derivation, first put

$$
\mathcal O_\alpha
=V^*\mathsf HL_\alpha
=\sum_j a_j\mathsf H_jL_{\alpha,j}.
\tag{13}
$$

The identity $\Gamma^*F=\mathsf BV=V-\mathsf D$, together with $\mathcal C_\alpha V=L_\alpha$, gives

$$
F^*\mathcal E_{{\rm sq},\alpha}F
=\frac{3i}{2}\left[
\mathcal O_\alpha-F^*\mathscr R\mathcal C_\alpha\mathsf D
-\left(\mathcal O_\alpha-F^*\mathscr R\mathcal C_\alpha\mathsf D\right)^*
\right].
\tag{14}
$$

On each component, scalar multiplication commutes with $L_s$ and $L_f$, so

$$
\begin{aligned}
a_j\mathsf H_jL_{\alpha,j}
={}&L_{s,\alpha,j}\mathsf H_ja_j
 +\mathsf H_jL_{f,\alpha,j}a_j\\
&+[a_j,\mathsf H_j]L_{\alpha,j}
 +[\mathsf H_j,L_{s,\alpha,j}]a_j.
\end{aligned}
\tag{15}
$$

Insert $a_ju=\mathsf B_ja_ju+d_j$ and use (8). The first two terms on the right of (15), summed over $j$, become

$$
\left(-L_{s,\alpha}^*\mathsf H+\mathsf M_{f,\alpha}\right)d
-L_{s,\alpha}^*\Gamma^*(\mathscr R\Gamma^*)Fu.
\tag{16}
$$

Equations (14)--(16) prove (11). Every discard term is zeroth order in $d$. In particular, no assertion that $L_j$ contains the factor $a_j$ is used.

## Quantitative remainder calculation

This section records the quantitative calculation. Its inputs beyond the preceding note are the scalar fast-jet budgets (17), now proved in the [standalone derivation](squeeze-scalar-jet.md#moving-floor-and-axis-jet).

Fix one binary geometry, meaning its axis and its lowest retained noncollision cut, and sum over its dyadic labels. All those labels use the same fast extraction kernel. Freeze

$$
a_j^0=a_j(b,0,z),\qquad
L_{s,\alpha,j}^0=L_{s,\alpha,j}(b,0,z).
$$

The batch calculation of the scalar factors gives

$$
\begin{aligned}
\|a-a^0\|_{\ell^2}
&\le C\sqrt n\,\frac{|t|^2}{B^2},\\
\|L_{s,\alpha}-L_{s,\alpha}^0\|_{\ell^2}
&\le Cn^{5/2}\,\frac{|t|^2}{B^3},\\
\|L_{f,\alpha}\|_{\ell^2}
&\le C\sqrt n\,\frac{|t|}{B^2}.
\end{aligned}
\tag{17}
$$

Here the Clifford norm is the norm of the corresponding physical covector. The quadratic fast dependence in (6) supplies the powers of $t$. The dyadic tensor-product identities sum the scalar factor derivatives before estimating them; they do not count the number of dyadic labels. Freezing only $t$ leaves the eigenvalues and spectral gradients of $X_e$ unchanged, so this calculation does not posit a full spectral Hessian bound at collisions. The standalone record proves the mixed scalar derivative budget in the second line, including the moving spectator cutoff.

The Gaussian estimates of [the preceding note](homogeneous-current-rank.md#gaussian-normal-row-and-the-original-fast-gate) and [the common fast band](common-fast-band.md) give, for each fixed integer $k\ge0$,

$$
\||t|^k\chi^{\rm f}\|
\le C_kn^{5k/2}B^{-k/2},\qquad
\||t|^kA_t\chi^{\rm f}\|
\le C_kn^{1+5k/2}B^{-k/2}.
\tag{18}
$$

The extra squeeze factor can also be seen directly. For a real centered Gaussian in $m$ real fast variables,

$$
\||t|^kA_t\chi^{\rm f}\|^2
=\left(\frac m2+k(k+1)\right)
\||t|^k\chi^{\rm f}\|^2,
\qquad m\le8n^2.
\tag{19}
$$

Since $a_j^0$ and the slow Clifford multiplier $L_{s,\alpha,j}^0$ commute with $\mathsf H_j$, only the differences in (17) enter the two commutators in $\mathfrak E_\alpha$. For a fixed geometry, apply the label-summed difference bound separately at the two ends of the rank-one kernel (4). Equations (17)--(18) give the row estimates

$$
\begin{aligned}
\|\operatorname{row}_j[a_j,\mathsf H_j]\|
&\le Cn^{13/2}B^{-3},\\
\|\operatorname{row}_j[\mathsf H_j,L_{s,\alpha,j}]\|
&\le Cn^{17/2}B^{-4},\\
\|\operatorname{row}_j(\mathsf H_jL_{f,\alpha,j})\|
&\le Cn^4B^{-5/2}.
\end{aligned}
\tag{20}
$$

For example, the first line uses the $\sqrt n\,B^{-2}$ coefficient in (17) and the $Cn^6/B$ norm of either $|t|^2\mathsf H$ or $\mathsf H|t|^2$. The second uses $n^{5/2}B^{-3}$ with the same Gaussian moment. The last uses $\sqrt n\,B^{-2}$ with the $Cn^{7/2}B^{-1/2}$ first squeeze moment. The adjoint column estimate is equivalent to the row estimate and sums the labels before taking the norm.

There are at most $9(n-1)$ binary geometries. Combining their rows costs at most the square root of this number. This changes the powers in (20) to $n^7$, $n^9$, and $n^{9/2}$, respectively. The full derivative column has the already established bound $Cn^2/r$, and $V$ is an isometry. Thus the first commutator row, composed with $L_\alpha$, and the second, composed with $V$, each have inverse-fourth-power size $Cn^9$.

Both kernel ends retain the original gate. There $\Omega\asymp\omega_j$, $B_j\ge c\delta\omega_j$, and $B_j\ge cR_0$. The resulting bounded weighted extensions are

$$
\boxed{
\|\Omega^2\mathfrak E_\alpha\Omega^2\|
\le Cn^9\delta^{-4},\qquad
\|\Omega\mathfrak E_\alpha\Omega\|
\le Cn^9\delta^{-2}R_0^{-2}.
}
\tag{21}
$$

These quantitative conclusions of (17)--(20) are justified with the distinct geometry radii retained in the [weighted aggregation](squeeze-scalar-jet.md#physical-weight-and-geometry-sum). They do not follow from the critical norm estimate on $K_\alpha$ alone.

## The actual discard row

The third estimate in (20), after the finite geometry sum, is

$$
\|\mathsf M_{f,\alpha}\|\le Cn^{9/2}B^{-5/2}.
\tag{22}
$$

At the prescribed exterior floor, in particular $R_0\gtrsim n$, this is absorbed into $Cn^3/B$. The other two summands in $\mathsf J_{d,\alpha}$ use only the established critical derivative and connection bounds, the $Cn$ norm of the squeeze row, and the gated analysis and synthesis bounds. Hence

$$
\boxed{
\|\Omega^{5/2}\mathsf J_{d,\alpha}d\|
\le Cn^3\delta^{-1}\|\Omega^{3/2}d\|.
}
\tag{23}
$$

Before absorption, the fast term in (22) has weighted norm at most $Cn^{9/2}\delta^{-1}R_0^{-3/2}$; the [complete estimate](squeeze-scalar-jet.md#actual-discard-weight) holds for every vector in the displayed weighted direct-sum space. The weight on the right is exactly the actual complete discard weight established in [Forced child fast source](forced-child-fast-source.md#transition-and-complete-discard). Thus this factorization uses that theorem's physical vector, rather than an ideal orthogonal fast complement or a derivative-weighted substitute.

## Exact original-gate overlap

The overlap left in $\mathsf T_{g,\alpha}$ is already an original-gate quantity. With $\mathscr G$ as in equation (23) of the preceding note,

$$
\boxed{\mathscr R\Gamma^*=-i\,\mathscr G\Gamma^*.}
\tag{24}
$$

Indeed, the common section is a real normalized bosonic Gaussian times a fast fermion vector independent of $t$. Integration by parts gives

$$
\langle A_t\chi^{\rm f},\zeta^2\chi^{\rm f}\rangle
=-\frac i2\langle\chi^{\rm f},
(t\cdot\partial_t\zeta^2)\chi^{\rm f}\rangle
=-i\langle\chi^{\rm f},
\zeta(t\cdot\partial_t\zeta)\chi^{\rm f}\rangle.
\tag{25}
$$

The slow real factors $\vartheta\sigma$ occur on both sides and preserve this identity. Since $t\cdot\partial_t\zeta$ is bounded and supported where $1\le|t|\le2$, the previously established Gaussian moments give, for every fixed positive integer $k$,

$$
\|(\mathscr R\Gamma^*)_j\|
\le C_kn^{5k}B_j^{-k}.
\tag{26}
$$

Thus the retained squeeze overlap has arbitrarily high fixed polynomial decay. Its estimate does not require a tail hypothesis on the physical input. This gate identity is independent of the provisional scalar jet estimates in (17).

## Complete inserted connection current and limitation

Retain the moving-floor row $\Phi_\alpha$ and the original gate row $\mathscr G$ from the complete current formula in [the preceding note](homogeneous-current-rank.md#complete-extraction-defect-and-gram-current). Substitution of (11) gives the exact identity

$$
\boxed{
\begin{aligned}
F^*\bigl(i[K_\alpha,A_s]-K_\alpha\bigr)F
={}&-F^*\Gamma\Phi_\alpha\Gamma^*F\\
&-F^*\bigl(\Gamma\mathcal C_\alpha\mathscr G^*
 +\mathscr G\mathcal C_\alpha\Gamma^*\bigr)F\\
&+\frac{3i}{2}(\mathsf Z_\alpha-\mathsf Z_\alpha^*).
\end{aligned}
}
\tag{27}
$$

The corrected coefficient charge contains $-K_\alpha$, so its connection contribution is the negative of (27). Equation (27) is insertion of the coefficient current between actual analyzed physical vectors. It is not an identification with the commutator of a pulled-back operator and a physical dilation: $F$ is a contractive frame, and the extraction and Gram currents remain necessary.

The actual sourced charge equation stays unchanged:

$$
\widehat D_\alpha Fu
=\sqrt\varepsilon\,(Fu)\Gamma_\alpha
 +Fg_\alpha+E_\alpha u,
\qquad
E_\alpha u=\widetilde{\mathcal R}_\alpha Vu
 +\Gamma\mathcal C_\alpha d.
\tag{28}
$$

Its inherited source retains its existing one-weight bound. The present calculation neither adds a $-W\eta$ term nor improves that inherited source's weight. It also leaves the moving-floor cost and the excited-child quadratic multiplier from the preceding note. The completed quantitative bounds (21) and (23) must be used in the full recursive frame and signed Gram/source current, with the physical massive band and virial domains justified. No exclusion of positive eigenvalues is claimed.
