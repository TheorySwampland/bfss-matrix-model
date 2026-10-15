# Fixed-partition fast vacuum

Date: 2026-10-16. Batch: 045. Status: an explicit fixed real-parameter external vacuum, curvature defect, and complementary gap for an arbitrary partition at every fixed rank. All children remain unrestricted within the narrow relative cone. The new deduction awaits independent review. The [entry](../ENTRY.md) was read in full.

## Result

Fix \(N=n_1+\cdots+n_r\), \(r\ge2\), and write

$$
b_i=\operatorname{diag}(c_{a,i}I_{n_a}+B_{a,i})_a,
\quad \sum_an_ac_a=0,
\quad \rho^2=\sum_an_a|c_a|^2,
\quad \min_{a\ne b}|c_a-c_b|\ge\delta\rho.
\tag{1}
$$

Assume \(\sum_a|B_a|<\epsilon\delta\rho\), with \(\epsilon\) sufficiently small and \(\rho>R_0\). No internal child gap, occupation bound, angular bound, or absolute child cutoff is imposed. Set

$$
\kappa_a^2=\sum_{i<j}\|[B_{a,i},B_{a,j}]_{\mathbb R}\|^2,
\qquad \kappa=\sum_a\kappa_a,
\qquad \kappa/\rho^2\le C_N\epsilon^2\delta^2.
\tag{2}
$$

There is an intrinsic, even, gauge- and Spin(9)-covariant normalized external section \(\chi(b)\), neutral under the coarse central torus. Its fast factor has trivial equal-block exchange character in the supplied natural exterior convention. Its rank-one projection is fixed at real parameter zero. The term “real-parameter vacuum” here means this undeformed reference section and projection; no claim that its fermion coefficients are real in one fixed Majorana coordinate system is needed.

For every fixed oscillator order \(m\),

$$
\begin{aligned}
\|E_\alpha(b)\chi(b)\|_{\mathcal W_\rho^m}
&\le C_m\kappa\rho^{-3/2},\\
\|H_{\rm ext}(b)\chi(b)\|_{\mathcal W_\rho^m}
&\le C_m\kappa/\rho,\\
0\le\langle\chi,H_{\rm ext}\chi\rangle
&\le C\kappa^2/\rho^3,\\
\|\nabla_b^j\chi(b)\|_{\mathcal W_\rho^m}
&\le C_{j,m}\rho^{-j}\qquad(j\ge1).
\end{aligned}
\tag{3}
$$

The norms use the unitary scaling \(t=\sqrt\rho\,Y\), with controlled normal frames. Covariant derivatives are understood when changing frames. The constants depend on the finite partition and fixed separation margins.

For \(P=|\chi\rangle\langle\chi|\), the full fast complementary form satisfies

$$
q_{\rm ext}[w]\ge c\rho\|w\|^2,
\qquad
T_Y[w]+\rho^2\||Y|w\|^2\le Cq_{\rm ext}[w],
\qquad Pw=0.
\tag{4}
$$

This is a gap on the complement of an approximate line. The line need not be an exact kernel at a noncommuting child. A fixed even interior cutoff gives a normalized section inside any prescribed fixed fast Dirichlet tube, preserves these conclusions after increasing \(R_0\), and changes (3) only by terms smaller than every prescribed inverse power of \(\rho\).

## Normal algebra

Let \(\mathfrak n\) be the off-block real color space and
\(d=\dim_{\mathbb R}\mathfrak n=N^2-\sum_an_a^2\).
On an \(ab\) matrix block,

$$
K_iZ=-i\bigl((c_a-c_b)_iZ+B_{a,i}Z-ZB_{b,i}\bigr),
\qquad
[K_i,K_j]Z=-i(F_{a,ij}Z-ZF_{b,ij}).
\tag{5}
$$

Thus \(\|K_i\|\le C\rho\), \(\|[K_i,K_j]\|\le C\kappa\). Define

$$
Lw=(K_iw)_i,\quad
S=L^*L=-\sum_iK_i^2\asymp\rho^2I,\quad
\Pi=I-LS^{-1}L^*,\quad
N_b=\ker L^*,\quad \dim_{\mathbb R}N_b=8d.
\tag{6}
$$

The frozen normal charge and its nonnegative average are

$$
\begin{aligned}
E_v&=\theta_f\cdot C_vp_Y
-\theta_f\cdot\sum_{i<j}(K_iY_j-K_jY_i)\otimes\gamma^{ij}v,
\qquad C_vY=\sum_iY_i\otimes\gamma^iv,\\
H_{\rm ext}&=\frac1{16}\sum_\alpha E_\alpha^2
=\frac12p_Y^2+\frac12\|J_bY\|^2+\widetilde M_N\ge0.
\end{aligned}
\tag{7}
$$

The Clifford contraction from the [multi-child normal lemma](multi-child-ungauged-normal-form.md#external-algebra-and-normal-oscillator) gives

$$
\widetilde M_N-V_{F,f}(b)
=-\frac i{16}\theta_f^T
\left[\sum_{k,i<j}K_kS^{-1}[K_i,K_j]
\otimes\gamma^k\gamma^{ij}\right]\theta_f,
\qquad
\|\widetilde M_N-V_{F,f}\|\le C\kappa/\rho.
\tag{8}
$$

This holds before residual gauge or torus restriction. Several noncommuting children merely replace a one-sided curvature by the two-sided difference in (5).

## Gaussian and curvature defect

Put

$$
\mathcal D=\sum_iK_i\otimes\gamma^i,
\quad W_c=S^{1/2},\quad W=I_9\otimes W_c,
\quad \Omega=(\Pi W\Pi)|_{N_b},
\quad J_F=\mathcal D(-\mathcal D^2)^{-1/2}.
\tag{9}
$$

The scalar-center matrices have gaps comparable to \(\rho\) on every root pair. Small relative \(B/\rho\) therefore gives \(|\mathcal D|\asymp\rho I\) and \(\Omega\asymp\rho I\). The real skew matrix \(J_F\) is an orthogonal complex structure. Its fermion vacuum line is characterized by

$$
\theta_f\cdot(ia-J_Fa)\,\psi_F(b)=0
\quad\text{for every real fast fermion vector }a.
\tag{10}
$$

Let

$$
\chi_B(b,Y)=\det(\Omega/\pi)^{1/4}
\exp\bigl(-Y^T\Omega Y/2\bigr),
\qquad \chi(b,Y)=\chi_B(b,Y)\psi_F(b).
\tag{11}
$$

The determinant is on \(N_b\). A covariant phase for \(\psi_F\) is fixed below; the projection needs no phase choice.

The exact identities

$$
-\mathcal D^2=S\otimes I-\sum_{i<j}[K_i,K_j]\otimes\gamma^{ij},
\qquad
[S,K_i]=-\sum_j\bigl(K_j[K_j,K_i]+[K_j,K_i]K_j\bigr)
\tag{12}
$$

and the positive Sylvester inverse give

$$
\||\mathcal D|-W_c\otimes I\|\le C\kappa/\rho,
\qquad
\|[W_c,K_i]\|\le C\kappa,
\qquad
\|[W,\Pi]\|\le C\kappa/\rho.
\tag{13}
$$

For the last bound, use \(U=WL-LW_c\) and
\([W,\Pi]=-US^{-1}L^*+LS^{-1}U^*\).
The [explicit Gaussian calculation](normal-fast-gaussian-curvature.md#sylvester-estimate) uses only these finite identities and therefore applies unchanged to this external representation. It gives

$$
\|C_v\Omega-|\mathcal D|C_v\|\le C\kappa/\rho.
\tag{14}
$$

Normality removes the scalar term in \(\mathcal DC_vY\), so
\(E_v=\theta_f\cdot(C_vp_Y-\mathcal DC_vY)\).
Applying (10) yields exactly

$$
E_v\chi
=\theta_f\cdot J_F(C_v\Omega-|\mathcal D|C_v)Y\chi.
\tag{15}
$$

Gaussian moments satisfy \(\|Y\chi\|_{\mathcal W_\rho^m}\le C_m\rho^{-1/2}\). Equation (15) proves the first and third lines of (3). No common noncommuting kernel is assumed.

## Exactly solvable comparison and gap

The same Gaussian is an exact vacuum of the auxiliary oscillator

$$
H_{\rm app}
=\frac12p_Y^2+\frac12Y^T\Omega^2Y
-\frac12\operatorname{tr}_{N_b}\Omega
+V_{F,f}(b)+\frac14\operatorname{tr}_{f}|\mathcal D|.
\tag{16}
$$

The bosonic and fermionic summands in (16) are separately nonnegative after their displayed ground-energy shifts. Their ground spaces are respectively the positive Gaussian and the one-dimensional line (10). Hence

$$
H_{\rm app}\chi=0,\qquad
H_{\rm app}\ge c\rho(1-P),\qquad
T_Y+\rho^2|Y|^2\le C(H_{\rm app}+\rho).
\tag{17}
$$

The gap is on the whole fast Clifford space, not just its neutral sector. At scalar centers it is the product of the ordinary root oscillators; positivity and the gap in (16) in fact follow directly from the positive frequencies of \(\Omega\) and \(|\mathcal D|\).

For a normal vector \(Y\), direct expansion gives

$$
\|J_bY\|^2
=\langle Y,W^2Y\rangle
-\sum_{i,j}\langle Y_i,[K_i,K_j]Y_j\rangle,
\qquad
\Pi W^2\Pi-\Omega^2=\Pi W(1-\Pi)W\Pi.
\tag{18}
$$

Equations (13), (18), and \(\kappa/\rho^2\le C\epsilon^2\) imply
\(\|(J_b^*J_b)|_{N_b}-\Omega^2\|\le C\kappa\).
The scalar shifts cancel to the same curvature order. Indeed, with \(V=LS^{-1/2}\),

$$
V^*WV-W_c=S^{-1/2}L^*(WL-LW_c)S^{-1/2}=O(\kappa/\rho),
\tag{19}
$$

so

$$
\operatorname{tr}_{N_b}\Omega
=8\operatorname{tr}_{\mathfrak n}W_c+O(\kappa/\rho),
\qquad
\operatorname{tr}_f|\mathcal D|
=16\operatorname{tr}_{\mathfrak n}W_c+O(\kappa/\rho).
\tag{20}
$$

Combining (8), (18), and (20) gives the form estimate

$$
\boxed{
|q_{\rm ext}[u]-q_{\rm app}[u]|
\le C\frac{\kappa}{\rho^2}q_{\rm app}[u]
+C\frac{\kappa}{\rho}\|u\|^2.
}
\tag{21}
$$

On \(Pu=0\), the second term is at most \(C\kappa/\rho^2\) times \(q_{\rm app}\). Choosing \(\epsilon\) small proves
\(q_{\rm ext}\ge c q_{\rm app}\) there and hence both claims in (4). This proof does not compare individual neutral charge kernels or require their existence at a noncommuting child.

Applying the difference of (7) and (16) to \(\chi\), whose quadratic moment is \(O(\rho^{-1})\), gives
\(\|H_{\rm ext}\chi\|_{\mathcal W_\rho^m}\le C_m\kappa/\rho\), proving the second line of (3). Its expectation has the stronger quadratic-curvature bound from (15); no such improvement is asserted for the actual physical quadratic part below.

## Covariance, neutrality, and exchange

Every operation in (6), (9), and (10) is equivariant under residual block gauge transformations and Spin(9). The coarse central torus commutes with \(\mathcal D\) and \(\Omega\), so it preserves the vacuum line. Its discrete charge and parity are constant under \(B_a\mapsto tB_a\), since no fermion frequency crosses zero. At scalar centers each complex color-root plane has sixteen complex fermion modes with eight filled; its central charge is zero and its parity is even. Thus the general line is neutral and even.

One can choose a unit section with exact covariance, rather than keeping an unspecified line character. At scalar centers the real eight-dimensional eigenspaces of \(\gamma(e_{ab})\) give the root vacuum lines. The Spin(8) stabilizer is connected and has no character on this determinant line, so each root line has a Spin(9)-equivariant unit section over \(S^8\). Its Berry one-form is zero: an invariant one-form on \(S^8\) would give a Spin(8)-fixed tangent covector. Products of these even sections give a parallel scalar-center section \(\psi_F(C)\). Connected block-color transformations act trivially on it; equivalently, their eight filled color determinants cancel the vacuum spin-lift weight.

To fix the exchange sign unambiguously, use the supplied [natural exterior convention](../input/openai/threshold-bound-state/sections/02-algebra.tex): \(T=\gamma^1\gamma^2\gamma^3\) polarizes the real spinors, and the gauge action is its natural exterior action. It fixes the empty vector \(|0_T\rangle\), including under block permutation matrices acting by color conjugation. When all centers lie in the last six spatial axes, \(\{T_f,J_F(C)\}=0\). The \(J_F\) annihilator is then a graph over the \(T_f\) annihilator: the corresponding projection has squared singular values \(1/2\). Its vacuum has the BCS form

$$
c\exp\left(-\frac12\sum_{i,j}Z_{ij}a_i^\dagger a_j^\dagger\right)|0_T\rangle,
\qquad Z^{\mathsf T}=-Z,
\qquad c>0,
\tag{22}
$$

and hence nonzero positive empty overlap. Gauge permutations preserve this phase. For scalar root planes in this six-dimensional subspace it agrees, after one constant phase choice, with the Spin(9) section above. Both scalar sections are parallel; the space of labeled distinct centers in nine dimensions is connected. Their permutation ratio is therefore constant, and the computation on the six-dimensional subspace makes it \(+1\). Permuting even root vacuum factors gives no additional graded sign.

For noncommuting children, the finite matrices and their vacuum projections satisfy
\(\|P_F(b)-P_F(C)\|\le C\epsilon\). Choose \(\epsilon\) so this is less than \(1/2\), and define

$$
\psi_F(b)=\frac{P_F(b)\psi_F(C)}{\|P_F(b)\psi_F(C)\|}.
\tag{23}
$$

The denominator is positive and uniformly separated from zero. Formula (23) transfers exact residual gauge covariance, Spin(9) covariance, evenness, and the trivial fast exchange character to the whole cone. The natural graded permutation of the retained child and center Clifford factors is still present; it is not an additional sign from the fast line. Away from scalar centers the Berry connection may be nonzero and is included among the derivative bounds below.

## Derivative and cutoff bound

Use the scalar-normal identification \(Y=T_by\). The finite matrices in (9), after dividing their positive frequencies by \(\rho\), range over a compact set with a uniform gap. Homogeneity gives

$$
\|\nabla_b^j\Omega\|\le C_j\rho^{1-j},
\qquad
\|\nabla_b^jJ_F\|+\|\nabla_b^jP_F\|\le C_j\rho^{-j}.
\tag{24}
$$

The phase in (23) obeys the same bounds, since the scalar-center section has controlled derivatives and the denominator is bounded below. Differentiating the normalized Gaussian produces a polynomial in \(\sqrt\rho\,y\), multiplied by \(\rho^{-j}\) and the same Gaussian. This proves the last line of (3) for every fixed \(j,m\). In particular

$$
\||Y|^\ell p_Y^k\nabla_b^j\chi\|
\le C_{j,k,\ell}\rho^{(k-\ell)/2-j}
\tag{25}
$$

for every fixed set of nonnegative integer orders, with any prescribed operator ordering absorbed into the constant.

Choose a smooth invariant even cutoff \(\beta(|y|)\), supported strictly inside \(|y|<K\) and equal to one on a smaller fixed ball. Normalize \(\chi^K=\beta\chi/\|\beta\chi\|\). The omitted Gaussian tail and any fixed number of its derivatives are bounded by a polynomial in \(\rho\) times \(e^{-c\rho K_0^2}\), where \(K_0>0\) is the inner radius. Hence (3), (24)--(25) persist with errors \(O_M(\rho^{-M})\) for arbitrary prescribed \(M\). Covariance, parity, and neutrality are exact after this cutoff.

If \(w\perp\chi^K\) in the Dirichlet fast tube, extend it by zero to the full fiber. Since \(\|P^K-P\|\) is exponentially small, (17) gives
\(q_{\rm app}[w]\ge c\rho(1-O(e^{-c\rho}))\|w\|^2\).
Equation (21) then proves (4) for the cut projection, with smaller fixed constants. The projection is a fixed real-parameter choice; it is not replaced by a complex transported projection when the Hamiltonian is later distorted.

## Actual quadratic and real-transport input

The physical frozen quadratic part is

$$
H_{\rm quad}
=H_{\rm ext}+\mathcal C_B(Y)
-(\widetilde M_N-V_{F,f}),
\qquad |\mathcal C_B(Y)|\le C\kappa|Y|^2.
\tag{26}
$$

Both extra terms satisfy the same relative bound as (21). Thus its complementary lower gap also holds for sufficiently small \(\epsilon\), and

$$
\|\mathcal C_B\chi^K\|
+\|(\widetilde M_N-V_{F,f})\chi^K\|
\le C\kappa/\rho+O_M(\rho^{-M}).
\tag{27}
$$

The actual full potential additionally has all triangle cubics
\(V_3=\langle J_bY,\Pi_{\mathfrak n}\mathcal F(Y)\rangle\), the fast quartic, and the linear \(V_F(Y)\). Evenness and (25) give the domain-ready fiber bounds

$$
\begin{gathered}
P^K V_3P^K=P^K V_F(Y)P^K=0,\\
\|V_3\chi^K\|+\|V_F(Y)\chi^K\|\le C\rho^{-1/2},
\qquad \|V_Y\chi^K\|\le C\rho^{-2}.
\end{gathered}
\tag{28}
$$

There is no restriction on how many triangles are present; at fixed rank their finite sum changes only the constants.

For retained coefficients on \(R<\rho<2R\), the averaged ungauged child identity gives

$$
\int\rho^{-3}\kappa^2|f|^2
\le CR^{-3}\sum_aq_{n_a}^{\rm ung}[f]+CR^{-2}\|f\|^2.
\tag{29}
$$

Indeed \(\kappa^2\le C\sum_aV_a\), and the sum of child Yukawa multipliers has norm at most \(C\sum_a|B_a|\le C\rho\). The formula is valid with every other factor as a spectator. It does not first impose child singlets and does not claim unweighted control of child kinetic or potential energy by the child Hamiltonian.

Finally consider the real direct product deformation
\((C,B_a,y)\mapsto(e^tC,\Phi_t^{(n_a)}B_a,e^{-t/2}y)\).
Uniform slow scaling and the reciprocal fast scaling transport the uncut section exactly to itself. The bounded child corrections change its normalized matrix parameters by \(O(|t|/\rho)\). Therefore the transported and fixed cut sections differ by

$$
\|\chi_t^K-\chi^K\|_{\mathcal W_\rho^m}
\le C_m|t|/\rho+O_M(\rho^{-M}),
\tag{30}
$$

and their fixed finite slow derivatives have the same weaker \(O(|t|/\rho)\) bound. No extra inverse radius per derivative is claimed for this difference: derivatives of a bounded child correction may be nondecaying. This is a real-axis transport statement for later fixed-projection form estimates, not a bounded complex gauge-flow assertion.

The result supplies the fixed fast projection and its quantitative inputs. Preservation of the actual parent form domain, identification of its physical retained coefficient, the mixed real forms, and the complex Schur inverse require their separate product-rule and coercivity arguments. No vacuum projection, child singlet condition, or energy cutoff was used to prove the full-fiber gap above.
