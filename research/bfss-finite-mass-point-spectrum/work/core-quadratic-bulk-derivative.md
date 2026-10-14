# Actual bulk quadratic metric derivative

The actual leading quadratic metric on the traceless bulk derivative has squared error $O(N^{-7/2})$ at fixed external gaps and peeled rank. This closes the differential row left in the [returned-metric calculation](core-quadratic-returned-metric.md), below the mass scale $N^{-10/3}$. A fixed ambient Hermite bank and a dimension-independent kinetic commutator retain the complete fast projection. The full even static complementary return remains a separate question.

This is a fifty-fourth-batch direct derivation, pending independent review. The accepted quadratic slice, Gaussian, intrinsic kinetic and connection-column inputs are used at their proved scope.

## Interface

Use the actual quadratic slice, intrinsic fast derivative, fixed selected spinor, and selected vacuum of the accepted returned-metric note. Write \(h\asymp N^{-2}\), \(\varepsilon=h/s\asymp N^{-5/2}\), and \(m=O_K(N)\). The actual real quadratic map is

$$
M_2(z)=\tfrac12ZH^*HZ^*-R_z^*\mathcal A_0^{-*}Z^*.
\tag{1}
$$

Let \(B\) denote the traceless bulk slow indices. The row is

$$
\mathcal R_Bw=\sum_{a\in B}J^*\theta_s(C_sM_2(z)e_a)h\nabla_a^F w,
\qquad J^*w=0.
\tag{2}
$$

The new coefficient budgets below, combined with the constant-kinetic transfer lemma below, give

$$
\boxed{\|\mathcal R_Bw\|^2
\le CN^{-7/2}\bigl(K_B(w)+\|w\|^2\bigr)
\le CN^{-7/2}\bigl(q_{\rm phys}[\psi]+\|u\|^2\bigr).}
\tag{3}
$$

This implies the requested \(CN^{-3}q_{\rm phys}+o(N^{-10/3})\|u\|^2\) bound. The moving-bank correction itself has squared bound \(CN^{-4}\|w\|^2\).

All coefficient sums below use operator norms and Euclidean coefficient norms. There is no trace over the slow spinor space, and no factor equal to the number of degree-two Hermite modes.

## Fixed ambient bank

Let \(V\) be the real ambient nine-tuple rectangular space and

$$
P=P_{\ker L}=I-L^*(LL^*)^{-1}L.
$$

Write the position probability covariance as \(\varepsilon S^2\), where \(S\) is positive on \(PV\), zero on \((1-P)V\), and uniformly bounded and bounded below on its range. To differentiate it, extend the positive covariance by the identity on the normal space, take its gapped square root, and multiply by \(P\). Thus \(S\) and its derivatives are ambient real matrices, without differentiating an arbitrary \(E_b\).

For \(z\in PV\), set \(y=\varepsilon^{-1/2}S^\dagger z\). Its distribution is the standard real Gaussian on \(PV\). On the fixed bank

$$
\mathcal E=\mathbb C\oplus\operatorname{Sym}^2(V_{\mathbb C})
$$

with the Frobenius symmetric-matrix metric, define

$$
\mathcal H_b(c,T)
=\left[c+\frac{y^tTy-\operatorname{Tr}(PT)}{\sqrt2}\right]\Omega'_v.
\tag{4}
$$

Every component contains the actual bosonic phase and actual fermion vacuum. Gaussian orthogonality gives

$$
\mathcal H_b^*\mathcal H_b(c,T)=(c,PTP),\qquad
\mathcal H_b\mathcal H_b^*=\Pi_{0\oplus2}.
\tag{5}
$$

This is a partial isometry from a fixed ambient bank onto the actual degree-zero and degree-two bank tensored with the actual fermion vacuum. It avoids any global moving-frame trivialization.

Choose a fixed real orthonormal basis of the ambient bank. For a standard ambient Gaussian \(\xi\), expand

$$
M_2(\sqrt\varepsilon S\xi)=\sum_\nu M_\nu(b)H_\nu(\xi).
\tag{6}
$$

The degree-two coefficient tensors are \(P\otimes P\)-supported. Set

$$
B_a=[\theta_s(C_sM_\nu e_a)]_\nu,\qquad
R_a=J^*\theta_s(C_sM_2e_a).
$$

Then, exactly,

$$
B_a=B_a\mathcal H_b^*\mathcal H_b,\qquad
R_a=B_a\mathcal H_b^*,\qquad R_aR_c^*=B_aB_c^*.
\tag{7}
$$

All \(M_\nu\) are real. Therefore the complete operator-valued symbol satisfies

$$
B(p)B(p)^*
=\sum_\nu\theta_s(C_sM_\nu p)^2
=\tfrac12\sum_\nu|M_\nu p|^2I_s
=\tfrac12\mathbb E|M_2(z)p|^2I_s
\le C\varepsilon^2N|p_B|^2I_s.
\tag{8}
$$

This is an output-side identity. It does not replace \(R_a^*R_c\) by a scalar or discard its middle fast projection. It applies to arbitrary bank-valued slow spinors.

## Coefficient derivative

Each term of (1) has the form

$$
X_1(z)^*T(b)X_2(z),
\tag{9}
$$

with finitely many rectangular Lie/Jordan copies and

$$
\|X_i(z)\|\le C|z|,\qquad
\|X_i(z)\|_{\rm HS}\le C\sqrt N|z|,\qquad \|T\|\le C.
\tag{10}
$$

The accepted finite-matrix coefficient-column budgets give

$$
\sum_{j\in B}\|\partial_jT\|_{\rm HS}^2\le CN^2,\qquad
\sum_{j\in B}\|\partial_jS\|_{\rm HS}^2\le CN^2.
\tag{11}
$$

These follow from the base rectangular derivative tensor's squared norm \(O(mN)\), the inverse derivative formula, and fixed-gap Gaussian functional calculus. The ambient derivative of \(P\) is included. Restricting to bulk directions only decreases those accepted all-direction bounds.

Parseval and the Gaussian fourth moment give

$$
C_0^2:=\sum_\nu\|M_\nu\Pi_B\|_{\rm HS}^2
\le CN\mathbb E|z|^4\le C\varepsilon^2N^3.
\tag{12}
$$

Differentiate (6) at fixed \(\xi\), with
\(\delta z_j=\sqrt\varepsilon(\partial_jS)\xi\).
A middle-map derivative has summed squared Hilbert–Schmidt norm at most

$$
C\mathbb E|z|^4\sum_j\|\partial_jT\|_{\rm HS}^2
\le C\varepsilon^2N^4.
\tag{13}
$$

Either differentiated outer factor has squared Hilbert–Schmidt norm at most
\(CN|z|^2|\delta z_j|^2\). Wick's formula yields

$$
\mathbb E\left[|z|^2\sum_j|\delta z_j|^2\right]
=\varepsilon^2\left(
\|S\|_{\rm HS}^2\sum_j\|\partial_jS\|_{\rm HS}^2
+2\sum_j\|S^*\partial_jS\|_{\rm HS}^2\right)
\le C\varepsilon^2N^3.
\tag{14}
$$

Consequently

$$
\boxed{C_1^2:=\sum_{j\in B,\nu}\|\partial_jM_\nu\|_{\rm HS}^2
\le C\varepsilon^2N^4.}
\tag{15}
$$

The Hilbert–Schmidt norm in (15) may include every slow input column; restricting those columns to bulk improves it. In particular
\(\sum_{j,a\in B}\|\partial_jB_a\|^2\le CC_1^2\).
This estimate differentiates the Wick coefficient, rather than inserting an uncontracted vacuum derivative before Wick contraction.

## Divergence

Put \(d_\nu=\sum_{j\in B}(\partial_jM_\nu)e_j\). For the middle derivative of (9),

$$
\begin{aligned}
\left|\sum_jX_1(z)^*(\partial_jT)X_2(z)e_j\right|
&\le C|z|\left(\sum_j\|\partial_jT\|_{\rm HS}^2\right)^{1/2}
\|X_2(z)\Pi_B\|_{\rm HS}\\
&\le CN^{3/2}|z|^2.
\end{aligned}
\tag{16}
$$

For the first outer-factor derivative, Cauchy–Schwarz gives
\(C(\sum_j|\delta z_j|^2)^{1/2}\sqrt N|z|\).
For the second, write \(X_2(\delta z_j)e_j=F_j\delta z_j\). The fixed bulk Lie/Jordan row satisfies
\(\|\sum_jF_jF_j^*\|\le CN\), giving the same bound.
Equation (14) controls both. Thus

$$
\boxed{D_0^2:=\sum_\nu|d_\nu|^2\le C\varepsilon^2N^5=O(1).}
\tag{17}
$$

This uses the rectangular factorization in (16); bare Cauchy–Schwarz over the slow coordinate count would lose an unnecessary power of \(N\).

## Output-side first-order term

The antisymmetric output coefficient is

$$
C_{jk}=B_jB_k^*-B_kB_j^*
=\sum_\nu[\theta_s(C_sM_\nu e_j),\theta_s(C_sM_\nu e_k)].
$$

Its divergence splits exactly as

$$
\begin{aligned}
\sum_j\partial_jC_{jk}
={}&\sum_\nu[\theta_s(C_sd_\nu),\theta_s(C_sM_\nu e_k)]\\
&+\sum_{\nu,j}[\theta_s(C_sM_\nu e_j),
\theta_s(C_s(\partial_jM_\nu)e_k)].
\end{aligned}
\tag{18}
$$

In the integration-by-parts identity, the first line is paired with the same bank Dirac column. The identity
\([\theta(x),\theta(y)]=2\theta(x)\theta(y)-\langle x,y\rangle I\)
and Young's inequality absorb a fixed part of the column square and its scalar principal form, leaving \(Ch^2D_0^2\|\phi\|^2\). It need not be bounded as an unrelated coefficient row.

For the second line, the same Clifford identity and whole-row Cauchy–Schwarz give

$$
\boxed{\|\beta^{(2)}\|_{\rm row}\le CC_0C_1
\le C\varepsilon^2N^{7/2}=O(N^{-3/2}).}
\tag{19}
$$

Indeed the first factor is the row indexed by \((\nu,j)\), with squared norm
\(\frac12\sum_{\nu,j}|M_\nu e_j|^2\); the second block is bounded by the coefficient sum \(C_1\). The scalar inner-product contraction has the same bound. No independent-partial-spinor assumption is made.

For \(T_B=-ih\sum_{a\in B}B_a\partial_a\), including its formal-adjoint divergence, these estimates give

$$
\begin{aligned}
\|T_B^*\phi\|^2
&\le C\varepsilon^2N K_B(\phi)
+ChC_0C_1\sqrt{K_B(\phi)}\|\phi\|
+Ch^2D_0^2\|\phi\|^2\\
&\le CN^{-7/2}\bigl(K_B(\phi)+\|\phi\|^2\bigr).
\end{aligned}
\tag{20}
$$

This is an output-side calculation; the separate transfer to \(T_B\) is still required.

## Moving bank

The intrinsic fast derivative retains the actual moving-frame connection and linear shear. Locally, its Gaussian action is a quadratic bosonic generator. On particle number at most two,

$$
\|d\Gamma(A)+a^*Ba^*+a\overline B a\|
\le C(\|A\|+\|B\|_{\rm HS}).
\tag{21}
$$

The actual Slater derivative creates one particle-hole pair, controlled by its Hilbert–Schmidt coefficient, and retains its Berry scalar. The accepted centered-column and Berry budgets, together with the ambient \(P\) derivative, therefore give

$$
\boxed{\sum_{a\in B}\|\nabla_a^F\mathcal H_b\|^2\le CN^2.}
\tag{22}
$$

The local Fock description proves this estimate; it is not a global trivialization assumption. Restriction to bounded excitation number prevents a factor equal to the dimension of \(\operatorname{Sym}^2V\).

Set \(W=\mathcal H_b^*w\). This belongs to the fixed ambient bank, and \(W_0=J^*w=0\). The exact identity is

$$
\mathcal R_Bw
=\sum_{a\in B}B_a h\partial_aW
-h\sum_{a\in B}B_a(\nabla_a^F\mathcal H_b)^*w.
\tag{23}
$$

Thus the ordinary constant bulk kinetic operator acts on \(W\), without replacing a covariant derivative by a flat one. From (12), (22),

$$
\left\|h\sum_aB_a(\nabla_a^F\mathcal H_b)^*w\right\|^2
\le Ch^2C_0^2N^2\|w\|^2\le CN^{-4}\|w\|^2,
\tag{24}
$$

and

$$
K_B(W)\le2K_B(w)+Ch^2N^2\|w\|^2.
\tag{25}
$$

If the original row is retained, both sources of its derivative are controlled:

$$
\sum_{j,a\in B}\|\nabla_jR_a\|^2
\le C(C_1^2+C_0^2N^2)\le C\varepsilon^2N^5=O(1),
\qquad
\left\|\sum_{a\in B}\nabla_aR_a\right\|
\le C(D_0+C_0N)=O(1).
\tag{26}
$$

The preferred constant-kinetic argument instead uses (23), so its derivative budget is only \(C_1=O(N^{-1/2})\).

## Constant-kinetic transfer and actual collar

The abstract lemma below uses \(L_B=1-h^2\sum_{a\in B}\partial_a^2\) on the fixed bank. If
\(\|T_B^*\phi\|^2\le a^2K_B(\phi)+b^2\|\phi\|^2\) and
\(D^2=\sum_{j,a\in B}\|\partial_jB_a\|^2\), its resolvent commutator yields

$$
\|T_BL_B^{-1/2}\|\le C(a+b+hD).
\tag{27}
$$

Equation (20) gives \(a+b=O(N^{-7/4})\), while (15) gives \(hD=O(N^{-5/2})\). Equations (23)–(27) prove the first inequality in (3). The accepted actual kinetic, canonical coefficient, and vacuum-column bounds give
\(K_B(w)\le K_{\rm all}(w)\le C(q_{\rm phys}[\psi]+\|u\|^2)\), yielding the second.

Use the same fixed enlarged transverse collar and buffered cut Gaussian as in accepted batch 53. Its difference from the full Gaussian, including the finitely many polynomial moments and derivatives used here, is exponentially small in \(N\). One may orthonormalize the cut degree-zero/two Gram matrix on \(1\oplus\operatorname{Sym}^2(PV)\); it differs from the identity exponentially and has a uniformly bounded positive inverse square root. This preserves the partial-isometry description and every bound above up to exponentially small terms. The cut coefficients remain real. No cutoff at an \(N\)-independent normal radius is introduced.




## Constant kinetic transfer

Here is the dimension-independent operator statement used in (27). Let $E,F$ be fixed Hilbert spaces, $p_j=-ih\partial_j$ on $\mathbb R^d$, and

$$
T=\sum_{j=1}^d A_j(x)p_j:L^2(E)\longrightarrow L^2(F),\qquad
L_\tau=\tau+\sum_jp_j^2,\qquad \tau>0.
\tag{28}
$$

The notation $L_\tau$ means the same scalar operator on either fixed Hilbert fiber. Suppose the bounded coefficients have first weak derivatives with

$$
D^2=\mathop{\rm ess\,sup}_x\sum_{k,j}
\|\partial_kA_j(x)\|_{E\to F}^2<\infty,
\qquad
\|T^*\phi\|^2\le a^2\langle\phi,L_\tau\phi\rangle.
\tag{29}
$$

Then

$$
\boxed{\ \|T L_\tau^{-1/2}\|\le a+C hD/\sqrt\tau.\ }
\tag{30}
$$

The constant is independent of $d$, $E$, and $F$. It is the ordinary derivative on the fixed bank that is used here, not an assumed flat intrinsic connection.

To prove (30), put $r_t=(L_\tau+t)^{-1}$. The resolvent representation and the first-order commutator give

$$
\begin{aligned}
[L_\tau^{-1/2},T]
&=\frac1\pi\int_0^\infty t^{-1/2}r_t[T,L_\tau]r_t\,dt,\\
[T,L_\tau]
&=ih\sum_{k,j}\bigl((\partial_kA_j)p_k+
 p_k(\partial_kA_j)\bigr)p_j.
\end{aligned}
\tag{31}
$$

Every formula is first interpreted between compact smooth sections; the second line is a form identity and requires no second derivative of a coefficient. The constant scalar resolvent has the row estimates

$$
\|r_t\|\le(\tau+t)^{-1},\qquad
\|(p_jr_t)_j\|\le C(\tau+t)^{-1/2},\qquad
\|(p_kp_jr_t)_{k,j}\|\le1.
\tag{32}
$$

These follow directly from their scalar Fourier multipliers. The coefficient row $(\partial_kA_j)_{k,j}$ and its corresponding block matrix each have norm at most $D$. In the first term in (31), use the full second-derivative column and the left $r_t$. In the second, use the first-derivative row on both sides. This yields

$$
\|r_t[T,L_\tau]r_t\|\le ChD/(\tau+t),
\qquad
\|[L_\tau^{-1/2},T]\|\le ChD/\sqrt\tau.
\tag{33}
$$

The integral is convergent both at zero and at infinity. In particular no dimension factor is introduced by bounding derivatives one at a time. Smooth approximation and the form identity extend (33) to the stated weak-derivative hypothesis.

By (29), $T^*L_\tau^{-1/2}$ is bounded by $a$. Its adjoint is the bounded extension of $L_\tau^{-1/2}T$. Subtracting the bounded commutator (33) gives (30). This also defines the closure of $T L_\tau^{-1/2}$, so no unproved domain equality is required.

In the actual application, $E$ is the fixed Hermite bank tensored with the fixed slow spinor space and $F$ is the slow spinor space. Set $\tau=1$. Equations (15), (20) give

$$
a\le CN^{-7/4},\qquad D\le CC_1\le CN^{-1/2},
\qquad hD\le CN^{-5/2}.
\tag{34}
$$

Thus (30), the exact moving-bank identity (23), and the intrinsic kinetic estimate give (3).

## Buffered coefficient extension

The constant-kinetic operator in (27) acts on the entire Euclidean slow-coordinate space at fixed block ranks and fixed selected-spinor label. Its coefficients can be extended there without extending the vacuum or choosing a global fast trivialization.

Let \(K\) be the closed slow support of the actual scalar observation channel. All constants below are at the fixed observation parameter. The accepted channel supplies fixed bounds on \(K\): a Hilbert–Schmidt radius \(\rho\), positive quadratic gap \(\gamma\), active augmented-symbol bound \(a_v\ge c_0\), positive corrected selected and fermionic gaps, and a positive one-particle Slater overlap. The internal operator-curvature bound tends to zero, so, for all sufficiently large \(N\), it lies below half any fixed admissible outer curvature threshold.

Choose a bounded safe open set \(U\) by increasing the radius to \(\rho+1\), decreasing each of those fixed gap/overlap lower bounds by a fixed factor, and imposing a fixed admissible outer curvature threshold. In particular, the graph condition is

$$
\Pi_0\Pi(b)\Pi_0|_{F_0}>q_*I
$$

for a fixed positive \(q_*\) smaller than the accepted bound on \(K\). This is a one-particle inequality. No lower bound on the determinant of a many-fermion overlap is used. The Gaussian and fermionic matrices defining the other conditions are the same ambient matrices used above, with the identity extension in the bosonic normal direction. The graph and covariance are consequently defined throughout \(U\).

There is a uniform positive Euclidean separation

$$
\boxed{\operatorname{dist}_{\rm HS}(K,U^c)\ge\delta>0,}
\tag{35}
$$

independent of \(N\), of the active label, and of internal eigenvalue multiplicities. Here is why the actual geometry supplies (35).

* The radius is \(1\)-Lipschitz in the Hilbert–Schmidt coordinate metric.
* The quadratic gap matrix
  \((\sum_iA_i^2)_{\rm left}-(\sum_iB_i^2)_{\rm right}\)
  has operator differential bounded by \(C_\rho|\beta|_{\rm HS}\). Its least eigenvalue has the same Lipschitz bound.
* The accepted ambient augmented symbol has
  \(\|\mathcal A_v(b)-\mathcal A_v(b')\|\le C|b-b'|_{\rm HS}\),
  uniformly in ranks and the selected label. Hence \(a_v=\sigma_{\min}(\mathcal A_v)\) is uniformly Lipschitz.
* On the slightly enlarged fixed quadratic-gap region, every inverse row and the corrected selected coefficient is a finite product/inverse of such bounded maps. Its operator differential is bounded by \(C|\beta|_{\rm HS}\). The same holds for the ambient bosonic positive matrix and the fermionic skew matrix. Singular values and their fixed gap conditions are thus uniformly Lipschitz.
* The occupied projector uses a real gapped sign functional calculus. Its operator differential is bounded by \(C|\beta|_{\rm HS}\). Consequently the least eigenvalue of \(\Pi_0\Pi\Pi_0|_{F_0}\) is uniformly Lipschitz. The reference \(\Pi_0\) and selected label are fixed during this derivative.
* The finite sum of internal operator commutator norms is uniformly Lipschitz on the bounded-radius region, since each differentiated commutator has two bounded-radius factors.

These are operator-norm statements, using finitely many spatial/spin copies. There is no sum over matrix eigenvalues or over the number of slow coordinates. Start with the radius and quadratic-gap enlargement; its bounds provide the uniform local Lipschitz constants for the later matrix functions. The minimum of each fixed margin divided by its uniform Lipschitz constant gives a positive \(\delta\) in (35). The curvature margin is fixed for sufficiently large \(N\). This uses the accepted fixed-gap channel and does not assert the same \(\delta\) for a shrinking-gap observation.

Set \(d_U(b)=\operatorname{dist}(b,U^c)\), and choose a fixed smooth profile \(\eta\) equal to zero on \((-\infty,1/4]\) and to one on \([1/2,\infty)\). The function

$$
\chi_0(b)=\eta(d_U(b)/\delta)
$$

is globally Lipschitz, vanishes on a collar of \(U^c\), equals one on a neighborhood of \(K\), and satisfies \(|\nabla\chi_0|\le C/\delta\) almost everywhere. This first weak derivative is already sufficient for (27).

If smooth coefficients are desired, convolve \(\chi_0\) with a nonnegative radial smooth probability kernel supported in the Euclidean ball of radius \(\delta/8\). The resulting \(\chi\) still satisfies

$$
0\le\chi\le1,\qquad \chi=1\ \hbox{on a neighborhood of }K,\qquad
\operatorname{supp}\chi\Subset U,\qquad
\boxed{|\nabla\chi|\le C/\delta=O(1).}
\tag{36}
$$

Convolution preserves the Lipschitz constant by averaging first weak derivatives; differentiating the mollifier and paying a dimension factor is unnecessary. No bound on a second derivative is needed. The radius condition makes \(U\) bounded for each fixed \(N\). The safe conditions, Hilbert–Schmidt distance, and radial smoothing are invariant under residual block conjugation, so \(\chi\) can retain that invariance. The bound in (36) is stronger than the sufficient \(O(\sqrt N)\) bound.

Define only the coefficient extension

$$
\widetilde M_\nu(b)=
\begin{cases}
\chi(b)M_\nu(b),&b\in U,\\
0,&b\notin U,
\end{cases}
\qquad
\widetilde B_a=[\theta_s(C_s\widetilde M_\nu e_a)]_\nu.
\tag{37}
$$

Because \(\chi\) vanishes before the boundary of \(U\), this is a global smooth coefficient (or a global locally Lipschitz coefficient if \(\chi_0\) is used), without a boundary distribution. There is no need to define \(\Omega'\), \(\mathcal H_b\), or the graph outside \(U\). The extended matrices remain real, and the exact output-side symbol identity holds with an extra factor \(\chi^2\). Thus its principal bound and \(C_0\) budget do not increase.

Let \(C_{0,\mathrm{all}}^2=\sum_\nu\|M_\nu\|_{\rm HS}^2\). The proof of (12), without the bulk restriction, still gives \(C_{0,\mathrm{all}}^2\le C\varepsilon^2N^3\). The derivative budget satisfies

$$
\begin{aligned}
\widetilde C_1^2
&=\sum_{j\in B,\nu}\|\partial_j(\chi M_\nu)\|_{\rm HS}^2\\
&\le2C_1^2+
2|\nabla_B\chi|^2 C_{0,\mathrm{all}}^2
\le C\varepsilon^2N^4.
\end{aligned}
\tag{38}
$$

Even \(|\nabla\chi|\le C\sqrt N\) would suffice here. For the divergence,

$$
\widetilde d_\nu=\chi d_\nu+M_\nu\Pi_B\nabla\chi.
$$

The complete bulk symbol identity (8), evaluated at the real vector \(\Pi_B\nabla\chi\), gives

$$
\widetilde D_0^2
\le2D_0^2+
2\sum_\nu|M_\nu\Pi_B\nabla\chi|^2
\le C\left(D_0^2+\varepsilon^2N|\nabla_B\chi|^2\right)
\le C\varepsilon^2N^5.
\tag{39}
$$

Therefore the global output estimate (20), its whole-row first-order coefficient bound, and the commutator budget in (27) all hold for \(\widetilde T_B=-ih\sum_{a\in B}\widetilde B_a\partial_a\), with the same powers of \(N\).

Finally, the actual \(u\), \(\eta=J^*u\), and \(w=u-J\eta\) have slow support in \(K\). Their bank coefficient \(W=\mathcal H_b^*w\) therefore has that same support. On the smooth actual chart core it extends by zero to the full slow-coordinate space as an \(H^1\) coefficient; the distance buffer prevents any boundary contribution. Estimate (25) passes this statement to the form closure. Since \(\chi=1\) on a neighborhood of \(K\),

$$
\widetilde T_BW=T_BW.
\tag{40}
$$

The whole-space resolvent argument is applied to \(\widetilde T_B\) and this zero extension of \(W\). Equations (38)–(40) close the extension issue without changing the actual observation, introducing a new physical localization cost, or losing a rank factor. The previously retained exponentially small transverse cut-vacuum errors are unaffected by this fixed slow cutoff.

## Complete metric row

Combining (3) with the accepted actual peeled/center estimate and fourth-and-higher normal remainder gives, with the complete intrinsic derivative retained,

$$
\boxed{
\|J^*\theta_s(C_s(A-I)h\nabla^F)w\|^2
\le CN^{-3}q_{\rm phys}[\psi]+CN^{-7/2}\|u\|^2.
}
\tag{41}
$$

The notation on the left denotes the full contracted row, with its coefficient order inherited from the exact charge. The Gaussian mean on the canonical coefficient is separately controlled by the preceding returned-metric theorem. The complete projected zeroth coefficient has the [physical curvature absorption bound](core-quadratic-curvature-absorption.md).

These statements do not bound every off-diagonal zeroth coefficient by its diagonal expectation. In particular the even vacuum/excited source still returns through the full actual complementary charge. The canonical comparison is not promoted to mass order merely by closing (41). The [covariant-return continuation](core-quadratic-covariant-return.md) records that remaining source and the actual shifted-cokernel improvement.

## Source

The exact unit entry was reread in full. The main task derived (28)--(34) and combined it with the actual coefficient-bank calculation supplied by one existing helper, which reused one finite-degree Fock helper. The partial-isometry bank, Wick coefficient derivatives, divergence contraction and moving-bank estimate above are new direct calculations. No external research source, numerical research calculation, other research unit, partner-local or linked derivation, or excluded batch material was used. Unchanged accepted proofs were not independently re-audited.

## Fifty-fifth-batch continuation

The fifty-fifth-batch [actual source calculation](core-quadratic-covariant-source.md) uses this output-side bank estimate to control the complete metric column on ordinary physical coefficients, including its unprojected moving vacuum and ordering. Its [canonical application](core-quadratic-mass-coefficient.md) improves the original coefficient to $h/s^2$; the full filtered mass comparison retains an excited-pair metric gap.
