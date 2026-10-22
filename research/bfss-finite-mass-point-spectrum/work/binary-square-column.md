# Physical binary square column

The seventy-third-batch [complete cubic coefficient calculation](binary-cubic-charge-factorization.md#sea-sign) corrects the sign of the axial Wick coefficient in (32), and the same positive-sign statement in the result paragraph below: its right side is **minus** $\frac1{4d^3}\sum_{r\ne e,q}\omega_q\theta_s^q(\Gamma^rv)\xi_{rq}$. The actual ground covariance is $(I-iJ_{\rm col}\otimes\Gamma^e)/2$ for the displayed $Y_z$ and $R_\partial$ conventions. The absolute bound (33), physical square, metric symbol, and normal-column size estimates are unchanged. This notice supersedes that coefficient's old sign; the new note gives the canonical-square sign check and the resulting complete cubic combination.

The thirty-ninth-batch [complete response graph](binary-response-form.md) bounds the entire reconstructed metric form by $O(N^{-5/6})$. The fortieth-batch [connected-response theorem](binary-connected-response.md) additionally controls the actual moving quartic and orbit-square responses at $O(N^{-5/6})$, and the mixed $SM$ term and two corrections to the vacuum derivative at $O(N^{-7/12})$. The leading derivative, Laplacian, noncommuting curvature and odd column remain unresolved. The [axial contraction](binary-axial-contraction.md) retains its separate frozen scope; the exact moving intertwiner does not remove its slow denominator or transport defects.

## Result

The complete physical column in [the finite Schur algebra](binary-schur-algebra.md) contains a genuine second slow derivative. The constant flat slow Laplacian cancels from its principal column, but the eliminated off-block gauge momentum contributes a nonconstant metric. Its exact principal coefficient is

$$
\boxed{
\sigma_2\!\left(Q\mathcal Q^2J\right)(b,\xi)
=\frac12Q\left|K_e^{-1}\sum_{r\ne e}[z_r,\xi_r]\right|^2\Omega(b).
}
\tag{1}
$$

Here $J u=\Omega u$, $P=JJ^*$, $Q=1-P$, and $\mathcal Q$ is the actual massless selected physical charge. The norm and square in (1) act in the missing off-block color space. The Gaussian is nondegenerate, so this column is nonzero whenever the displayed linear map of $z$ is nonzero. Neither the orbit spin nor the density can cancel a second-order coefficient.

Consequently the natural first kinetic premise $\|p_*u\|^2\le CN^{7/3}$, even supplemented by a small selected slow charge, does not imply the proposed uncontracted even-column bound. There is also an independent issue with the odd-column target: at the scalar axial slow jet, its leading multiplier is the actual mixed Yukawa column, whose norm is exactly $\sqrt{32NM/d}$, with $M=N-1$. At $d\asymp N^{5/6}$ this is $N^{7/12}$, exceeding the sufficient target $N^{5/12}$. These statements concern the actual square column, not separate source defects.

The second derivative can nevertheless be handled in a form pairing. For the leading Schur row $G\chi_1R^2$, its complete reconstructed metric contribution, including derivatives of the moving vacuum, is $O(N^{-5/6})$ using the established local mixed graph and adjoint retained-row bound. Thus the surviving principal coefficient is an obstruction to the uncontracted norm route, not evidence that the row-contracted target fails. The full row still requires a combined estimate for the remaining geometric and interaction column. No such cancellation is proved here.

One scalar-axis Wick contraction does reveal a useful additional cancellation: the principal slow symbol of $P R_\partial E^{-2}Y_zJ$ is $\frac1{4d^3}\sum_{r,q}\omega_q\theta_s^q(\Gamma^rv)\xi_{rq}$, with singleton weights $\omega_q=1,N$. Its first-derivative contribution is already subtarget. This is a frozen-fast symbol calculation, not a replacement of the moving joint inverse.

This is thirty-eighth-batch exploration, pending independent review. [ENTRY.md](../ENTRY.md) was read in full. One focused helper checked the reconstructed principal symbol; the exact Hamiltonian decomposition and the form estimate below are developed here. The preceding finite Schur construction and moving inverse bounds are inputs. The original positive point-spectrum question remains unresolved.

## Exact reduced Hamiltonian

Use the Hermitian bracket and trace metric of [the accepted charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex). The binary slice and all signs are those of [the exact slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). Let $(n_A)$ be a real orthonormal off-block color basis and set

$$
w_A=-K_e^{-1}n_A,\qquad [w_A,b_e]=n_A,
\qquad j=|\det K_e|.
\tag{2}
$$

Define scalar differential operators and the orbit-spin multiplier by

$$
\begin{aligned}
L_A&=-\sum_{r\ne e}\langle[w_A,b_r],p_{z_r}\rangle,\\
M_A&=-\sum_{r\ne e}\langle[w_A,z_r],p_{b_r}\rangle,\\
S_A&=-\frac i2\theta^{\mathsf T}\operatorname{ad}(w_A)\theta,
\qquad T_A=L_A+M_A+S_A.
\end{aligned}
\tag{3}
$$

All coefficients remain to the left of derivatives. The binary symmetric-pair identity puts $[w_A,b_r]$ in the fast color space and $[w_A,z_r]$ in the slow color space. Thus (3) is exactly the missing ambient $e$-momentum reconstructed from the full Gauss law. It includes the mixed slow–fast spin generator. No intermediate vector has been declared a separate child singlet.

After conjugation to flat measure, the direct slow momentum is

$$
\pi_h=p_h+\frac i2\partial_h\log j.
\tag{4}
$$

Because $j$ and $w_A$ depend only on $b_e$, every reconstructed slow derivative in (3) is transverse and acquires no additional density term. The operators $L_A$, $M_A$, and $S_A$ are symmetric on the localized smooth core. Moreover $S_A$ commutes with both $L_A$ and $M_A$: its coefficients depend only on $b_e$, while the latter differentiate $z$ and $b_\perp$.

Gauge integration of the ambient kinetic form gives the exact identity

$$
\boxed{
\mathcal Q^2
=\frac12\sum_h\pi_h^*\pi_h
 +\frac12p_z^2+\frac12\sum_AT_A^2+V(b,z)+Y(b,z)
}
\tag{5}
$$

on physical slice sections. This also follows from the full massless square identity before pulling back to the slice. It is useful to derive (5) from the form: every tangent component of the ambient gradient restricts to its corresponding slice derivative, and every missing component is exactly (3). In this derivation the orbit and density are retained before any expansion.

Writing $F^0_{ij}=[b_i,b_j]$, $F^1_{ij}=[b_i,z_j]+[z_i,b_j]$, and $F^2_{ij}=[z_i,z_j]$, with $z_e=0$, the potential is

$$
\begin{aligned}
V&=V_s+V_q+V_c+V_4,\\
V_s&=\frac12\sum_{i<j}|F^0_{ij}|^2,
&V_q&=\frac12\sum_{i<j}|F^1_{ij}|^2,\\
V_c&=\sum_{i<j}\langle F^0_{ij},F^2_{ij}\rangle,
&V_4&=\frac12\sum_{i<j}|F^2_{ij}|^2.
\end{aligned}
\tag{6}
$$

The missing cubic-in-$z$ term vanishes by orthogonality of the slow and fast color spaces. The Yukawa term splits exactly as

$$
\begin{aligned}
Y&=Y_s(b)+Y_f(b)+Y_z(z),\\
Y_z&=-\frac i2\theta^{\mathsf T}
       \bigl(\operatorname{ad}(z_r)\otimes\Gamma^r\bigr)\theta.
\end{aligned}
\tag{7}
$$

The first two summands contain two slow and two fast Clifford variables, respectively; $Y_z$ contains one of each. Finally,

$$
\frac12\sum_h\pi_h^*\pi_h
=\frac12p_b^2+U_j,
\qquad
U_j=\frac14\Delta_b\log j+\frac18|\nabla_b\log j|^2.
\tag{8}
$$

Thus the density is an explicitly retained scalar multiplication operator. It drops from the off-diagonal column only after using $QU_jJ=0$.

## Complete parity column

Normalize fast fermion parity to be $+1$ on $P$. The scalar differential operators, all bosonic potentials, and $Y_s+Y_f$ are fast-even. Each $S_A$ and $Y_z$ is fast-odd. Equations (3)–(8) therefore give

$$
\begin{aligned}
\mathcal H_0={}&\frac12p_b^2+U_j+\frac12p_z^2
 +\frac12\sum_A(L_A+M_A)^2+\frac12\sum_AS_A^2
 +V_s+V_q+V_c+V_4+Y_s+Y_f,\\
\mathcal H_1={}&Y_z+\sum_AS_A(L_A+M_A),\\
H_0&=Q\mathcal H_0P,\qquad H_1=Q\mathcal H_1P.
\end{aligned}
\tag{9}
$$

These are independent of the selected spinor as physical Hamiltonian expressions; the projection $P$ can still depend on that spinor away from commuting backgrounds. In particular the selected fast square is not substituted for the physical quadratic Hamiltonian.

For an explicit moving-section version, put

$$
\mathcal F_b=\frac12p_z^2+\frac12\sum_AL_A^2+V_q+Y_f.
\tag{10}
$$

Since $V_s$, $Y_s$, and $U_j$ commute with $P$, the complete even column is

$$
\boxed{
\begin{aligned}
H_0Ju=Q\Big[& (\mathcal F_b\Omega)u
 -i\sum_h(\partial_h\Omega)p_hu-\frac12(\Delta_b\Omega)u\\
&+\frac12\sum_A\{L_A,M_A\}(\Omega u)
 +\frac12\sum_AM_A^2(\Omega u)\\
&+\left(\frac12\sum_AS_A^2+V_c+V_4\right)\Omega u\Big].
\end{aligned}}
\tag{11}
$$

Every derivative in the ordered compositions in (11) acts on all coefficients to its right. In particular $M_AL_A$ differentiates the background in $L_A$; setting the transverse background to zero before this differentiation would discard a real term. The complete odd column is

$$
\boxed{
H_1Ju=Y_z\Omega u+\sum_AS_AL_A\Omega u+\sum_AS_AM_A(\Omega u).
}
\tag{12}
$$

The right side is already fast-odd and hence has zero $P$ projection. Equation (12) is first order in the slow input. Equation (11) is second order solely through its displayed $M_A^2$ term. All vacuum derivatives and orbit-spin terms remain present.

## Principal metric and its size

For a slow covector $\xi$, set

$$
\Lambda_b(\xi)z=K_e^{-1}\sum_{r\ne e}[z_r,\xi_r].
\tag{13}
$$

Up to an immaterial common sign, this is the vector of principal symbols of the $M_A$. The full slow principal symbol of the charge is the direct slow Clifford symbol plus $-\theta_f(\Gamma^ev)\cdot\Lambda_b(\xi)z$. Their anticommutator is zero because their color Clifford families are orthogonal. Squaring gives

$$
\sigma_{p_b^2}(\mathcal Q^2)(b,z,\xi)
=\frac12\left(|\xi|^2+|\Lambda_b(\xi)z|^2\right)I.
\tag{14}
$$

This proves (1) directly from the charge as well as from (5). The full Gauss reduction has already supplied the second summand; applying the Gauss law again cannot remove it.

Let $Z_b=\langle\Omega,zz^{\mathsf T}\Omega\rangle$. Its spectrum is comparable to $d^{-1}$. Gaussian contraction gives the exact norm of the coefficient in (1):

$$
\boxed{
\left\|\frac12Q|\Lambda_b(\xi)z|^2\Omega\right\|^2
=\frac12\operatorname{Tr}\left[
 \left(Z_b^{1/2}\Lambda_b(\xi)^*\Lambda_b(\xi)Z_b^{1/2}\right)^2
\right].
}
\tag{15}
$$

The projection subtracts exactly the Gaussian expectation of the quadratic polynomial. The possible Gaussian phase does not change this computation, and the fermion factor remains the same vacuum. The resulting column has bosonic occupation two, so every fixed excitation weight changes (15) by a fixed factor.

The singleton trace Gram and bracket norm give

$$
\|\Lambda_b(\xi)\|_{\mathrm{op}}\le Cd^{-1}|\xi|,
\qquad
\|\Lambda_b(\xi)\|_{\mathrm{HS}}\le Cd^{-1}|\xi|_*,
\tag{16}
$$

where the squared norm $|\xi|_*^2$ has weight one on child directions and weight $N$ on normalized center directions. Therefore

$$
\left\|\frac12Q|\Lambda_b(\xi)z|^2\Omega\right\|
\le Cd^{-3}|\xi|\,|\xi|_*.
\tag{17}
$$

For an exact witness, specialize to scalar axial children and take one normalized transverse-center covector $\xi$ of magnitude one. Then $K_e=dJ_{\rm col}$, the center acts on the cross space with magnitude $\lambda=\sqrt{N/M}$, and

$$
|\Lambda_b(\xi)z|^2=\frac{\lambda^2}{d^2}|z_r|^2,
\qquad
\left\|\frac12Q|\Lambda_b(\xi)z|^2\Omega\right\|
=\frac{\lambda^2\sqrt M}{2d^3}
=\frac{N}{2\sqrt M\,d^3}.
\tag{18}
$$

Thus this coefficient is nonzero even at the most symmetric background. Its size at natural separation is $N^{-2}$; multiplying it by an uncontrolled second derivative is still not an $L^2$ estimate.

At any fixed rank, choose compact residual-gauge-equivariant slow data in a region where this coefficient is nonzero and add a perturbation $\varepsilon\ell^{-1}e^{i\ell c_r}\varphi$. Here $c_r$ is a normalized transverse center coordinate and $\varphi$ is a fixed smooth physical slow section. The perturbation and its first derivatives remain bounded as $\ell\to\infty$, while its image under the second-order column grows linearly in $\ell$. Lower-order column terms remain bounded. Taking $\varepsilon$ as small as needed preserves any first-derivative kinetic allowance and any positive allowance on $\|su\|$. A fixed admissible background vector can be added and the result normalized. This proves that first kinetic control plus small charge is not a sufficient norm-domain premise for $H_0Ju$.

This argument does not concern the more restrictive class of a particular cutoff of a fixed child zero state, for which an additional uniform regularity theorem might be available. Such a theorem would be an extra input, not a consequence of the stated first kinetic estimate.

## Odd interaction at the scalar jet

At scalar axial children, $L_A=0$. The exact singleton mixed-Yukawa contraction is

$$
\|Y_z\Omega u\|^2=\frac{32NM}{d}\|u\|^2.
\tag{19}
$$

For completeness, write $Y_z=i\theta_f^{\mathsf T}\mathcal A(z)\theta_s$. The restricted Casimir gives $\operatorname{Tr}\mathcal A^*\mathcal A=16N|z|^2$. The imaginary fast covariance vanishes after Gaussian contraction because $\operatorname{Tr}(T_q^*J_{\rm col}T_{q'})=0$. The remaining slow Clifford contraction is one quarter of this trace, and $\langle|z|^2\rangle=8M/d$. This proves (19) on the whole slow Clifford module. It is also the exact calculation recorded in [the collective binary calculation](binary-collective-band.md#mixed-yukawa-contraction).

The orbit-spin column and row have the rank-uniform bound

$$
\left\|\psi\mapsto(S_A\psi)_A\right\|
 +\left\|(\psi_A)_A\mapsto\sum_AS_A\psi_A\right\|
\le C\frac{\sqrt{NM}}d=Ct.
\tag{20}
$$

To obtain it, group each of the fixed sixteen spin components into the color-Dirac matrix $\sum_qT_q\otimes\theta_s^q$, whose norm is $O(\sqrt N)$. The fast Clifford column has squared norm $O(M)$. Multiplication by $K_e^{-1}$ supplies $d^{-1}$. This is an operator bound, including slow–fast entanglement.

For a slow jet with $p_hu=0$, the established moving-vacuum derivative estimate gives

$$
\|(M_A(\Omega u))_A\|
\le C\left(d^{-3/2}t+N\sqrt M\,d^{-5/2}\right)\|u\|.
\tag{21}
$$

Together with (12) and (20), this shows at natural separation

$$
H_1Ju=Y_z\Omega u+O_{X_k}(N^{-5/12})\|u\|
\qquad\text{at the scalar axial zero-derivative jet}.
\tag{22}
$$

The leading term has norm $\sqrt{32NM/d}=O(N^{7/12})$. Equation (22) is a statement about the actual differential coefficient at that jet, not an asserted global lower bound for every compact low-child state. It shows that the proposed $N^{5/12}$ estimate cannot be justified by a uniformly small pointwise odd multiplier. Any improvement must use the chosen input or, more promisingly, the contracted Schur row and its supersymmetric cancellations.

## Form control of the reconstructed metric

Let $\mathbf M\psi=(M_A\psi)_A$. The Clifford relation in [the moving reconstructed estimate](binary-joint-regularity.md#reconstructed-derivative-in-the-moving-frame) gives $\|\mathbf M\psi\|^2=2\|R_\partial\psi\|^2$. Its established bound is therefore

$$
\|\mathbf M\psi\|
\le Cd^{-3/2}\|(\mathcal N_B+1)^{1/2}p_*\psi\|
 +CNd^{-5/2}\left(\|a\psi\|_{\ell^2}+\sqrt M\|\psi\|\right).
\tag{23}
$$

On the natural data $f=Ju$, the first kinetic premise and the differentiated-vacuum bound imply

$$
\|\mathbf Mf\|=O(N^{-1/12}).
\tag{24}
$$

For a retained test vector $v$, first consider the leading Schur adjoint response

$$
\phi=R^2\chi_1Cv,
\qquad R=(E+QsQ)^{-1},\quad G=C^*.
\tag{25}
$$

The adjoint finite-output estimate established in the preceding batch gives $\|R\chi_1Cv\|_{X_k}\le C_k\delta\|v\|$ without differentiating $v$. Applying one further inverse and its local mixed graph gives, near the support of $f$,

$$
\|\phi\|_{X_k}\le C_kd^{-1/2}\delta\|v\|,
\qquad
\|(\mathcal N_B+1)^{1/2}p_*\phi\|
\le CN^{3/4}\delta\|v\|.
\tag{26}
$$

A compact slow cutoff equal to one near that support is implicit in the derivative estimate. Its commutator with $\mathbf M$ is covered by (23) with the derivative replaced by the weighted cutoff gradient, and has lower order. With $\delta=N^{-1/4}$, equations (23)–(26) yield

$$
\|\mathbf M\phi\|_{\operatorname{supp}f}
\le CN^{-3/4}\|v\|.
\tag{27}
$$

Integration by parts is now legitimate on the localized form domain and gives

$$
\boxed{
\left|\left\langle v,
G\chi_1R^2Q\frac12\sum_AM_A^2Ju\right\rangle\right|
=\frac12|\langle\mathbf M\phi,\mathbf MJu\rangle|
\le CN^{-5/6}\|v\|.
}
\tag{28}
$$

Equation (28) includes the terms where $M_A^2$ differentiates the moving Gaussian or fermion vacuum; it is not an estimate of only its Hessian symbol. It defines the contracted metric contribution by form duality for first-derivative input, without asserting that the uncontracted square column lies in $L^2$.

For the complete finite Schur row, put $\phi=W_\chi^*Cv$. The same proof of (28) applies if its local mixed graph satisfies

$$
\|\phi\|_{X_k}\le Cd^{-1/2}\delta\|v\|,
\qquad
\|(\mathcal N_B+1)^{1/2}p_*\phi\|
\le CN^{3/4}\delta\|v\|.
\tag{29}
$$

This is a precise remaining row-regularity premise here. The adjoint correction $R\chi_1VR^2\chi_2Cv$ can be treated with the existing forward $VR$ map after $R\chi_2Cv$. The other correction $R^2\chi_1VR\chi_2Cv$ requires an $RV$ estimate on its non-finite-excitation inner vector, or a matching negative-weight dual argument. The finite-output adjoint lemma alone does not provide that positive-weight graph automatically. No such extension is silently assumed in (29).

## Axial Wick diagnostic

There is a concrete cancellation beyond a norm estimate in one part of the odd row. This paragraph computes only a frozen-fast principal slow symbol. It does not replace $R$ by $E^{-1}$ in the physical Schur expression.

At the scalar axis write $T_q=J_{\rm col}\Delta_q$, where the real symmetric matrices $\Delta_q$ commute with $J_{\rm col}$ and

$$
\operatorname{Tr}_{\mathbb R}(\Delta_q\Delta_{q'})
=2\omega_q\delta_{qq'},\qquad
\omega_q=1\ \text{on the child},\quad \omega_q=N\ \text{on the center}.
\tag{30}
$$

In the conventions of (3) and (7), the two frozen operators are

$$
\begin{aligned}
R_\partial^{\rm ax}
 &=d^{-1}\sum_{r,q}\theta_f(\Gamma^ev)\cdot\Delta_qz_r\,p_{rq},\\
Y_z&=i\sum_{r,q}\theta_f^{\mathsf T}
       \bigl(J_{\rm col}\Delta_qz_r\otimes\Gamma^r\bigr)\theta_s^q.
\end{aligned}
\tag{31}
$$

The vector $Y_z\Omega u$ has one fast boson and one fast fermion, so $E^{-2}$ is exactly $(2d)^{-1}$ on this range at the scalar axis. In the contraction of (31), the real fast covariance gives $\operatorname{Tr}(\Delta_qJ_{\rm col}\Delta_{q'})=0$. The imaginary covariance contributes a second color complex structure and $\Gamma^e$ in spin. The two color complex structures cancel with the two factors of $i$, and $(\Gamma^ev)^{\mathsf T}\Gamma^e\Gamma^r=v^{\mathsf T}\Gamma^r$. Using $\langle z_r^Az_s^B\rangle=\delta_{rs}\delta_{AB}/(2d)$ therefore gives

$$
\boxed{
\sigma_1\!\left(P R_\partial E^{-2}Y_zJ\right)(\xi)
=\frac1{4d^3}\sum_{r\ne e,q}
   \omega_q\theta_s^q(\Gamma^rv)\xi_{rq}.
}
\tag{32}
$$

The selected slow kinetic Clifford relation applies to the contracted sum. Since $\omega_q^2\le N\omega_q$, its frozen first-derivative part obeys

$$
\left\|\frac1{4d^3}\sum_{r,q}\omega_q
             \theta_s^q(\Gamma^rv)p_{rq}u\right\|
\le C\sqrt N\,d^{-3}\|p_*u\|
=O(N^{-5/6}).
\tag{33}
$$

If the complete slow charge is small, its exact positive center decomposition also bounds $\|p_cu\|$ by $C\|su\|$. The child and center terms in (33) can then be estimated separately and are smaller still. No child-singlet substitution inside an inverse is involved in this observation.

Equation (32) eliminates an extensive trace loss in this one contraction. It leaves open the zero-order terms generated by differentiating the coefficient and vacuum, the replacement of $E^{-2}$ by the moving joint denominator, and the other ordered terms of $W_\chi$. In particular it is not a cancellation of the entire physical $H_1$ against $H_0$, and it supplies no bound for their sum under the actual inverse.

## Remaining estimate

The exact remaining object is obtained by inserting (11) and (12) into $GW_\chi HJu$. The direct slow-Laplacian column is first order after projection; the reconstructed metric is naturally a form contribution; and the complete odd column retains the mixed Yukawa interaction. The child potential and child Yukawa multipliers vanish from the direct off-diagonal column by commutation with $P$, while their effect on the moving fast line and on the joint inverse remains fully present.

The accepted finite Schur remainder is still $O(N^{-7/12})$, and the retained compression differs from the complete slow selected charge by $O(N^{-5/6})$ on the natural child ball. The work above changes neither result. It replaces the proposed automatic first-derivative interpretation of the square column by its actual differential and form structure.

What remains is a combined estimate for the Schur contraction of the nonmetric terms in (11)–(12), together with the full-row graph (29) if the metric is treated by (28). In particular, the scalar-axis Yukawa norm by itself gives only the previous $N^{-1/3}$ allowance after the parity row estimate; its further cancellation must occur inside the ordered Schur contraction. Neither additional child second derivatives nor a common-sixteen correction nor an exact positive spectral atom is supplied by this note.
