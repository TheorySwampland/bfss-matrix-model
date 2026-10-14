# Signed horizontal balance and the actual Hardy defect

## Result

The physical Gauss equation cancels the complete cubic anomaly in the first Yukawa charge commutator. The resulting horizontal Dirac operator has a signed angular correction that can be retained exactly. On an actual diffuse mass observation, its complete squared equation gives a natural-scale equality with an error tending to zero.

There is also a quantitative obstruction to saturating the scalar [horizontal Hardy inequality](core-diffuse-algebra.md). Equal-plane brackets of the scalar curls generate the physical Gauss action. Pairing these brackets with the fermion color generators removes the real scalar curvature of the Hardy completion. A sharp rank power for the adjoint–fermion Casimir coupling then forces a positive completed-square defect on every nonvanishing actual diffuse observation. No derivative of that defect is assumed small.

Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},
\qquad \delta=hs,\qquad
U=s^2v,\qquad r=|y|.
\tag{1}
$$

The potential $v$, real curl fields $\mathscr C_{a,ki}$ and scalar curl form $\mathcal H$ have exactly the conventions of the preceding note:

$$
v=\frac12\sum_{k<i}\|[y_k,y_i]_{\mathfrak g}\|_{\rm HS}^2,
\qquad
\mathcal H[z]=h^2\sum_{a,k<i}\|\mathscr C_{a,ki}z\|^2.
\tag{2}
$$

Write $\mathcal C_F[z]=\sum_a\|G_a z\|^2$ for the fermion color Casimir form, and retain the actual Yukawa multiplier $\Phi=\delta\mathcal J(A(y))$. The new signed identity is

$$
\boxed{
\mathcal H[z]+\frac{h^2}{8}\langle z,\mathscr A z\rangle
=\sum_j\|(hF_j+s\,\partial_jv)z\|^2-\frac{\mathcal E[z]}{16}.
}
\tag{3}
$$

Here $\mathscr A$ is the explicit first-order angular fermion operator in (13), $F_j=\mathcal J(\partial_jA)$, and the exact remainder is specified in (17). For a compact physical vector supported where $r\le\rho$ and $s\|A(y)\|\le M$, with $n=\|z\|$ and $e=q_L[z]$,

$$
|\mathcal E[z]|\le C_{\rho,M}\sqrt e\,(n+\sqrt e).
\tag{4}
$$

In particular the actual observation $w=\beta(s\mu(\omega)/M_0)\chi u$ from the preceding note, with mass-window input $u$, satisfies

$$
\boxed{
s^2\mathcal H[w]+\frac{h^2s^2}{8}\langle w,\mathscr A w\rangle
=\|\nabla(\Phi+U)w\|^2
+O_{\chi,M_0}(h^{1/4}\|w\|+h).
}
\tag{5}
$$

In (5), $\nabla(\Phi+U)$ is a multiplication-operator column, not the derivative of the product $(\Phi+U)w$.

For this same actual observation there are constants $c_{\chi,M_0}>0$ and $C_{\chi,M_0}<\infty$ such that

$$
\boxed{
\begin{aligned}
s^2\mathcal H[w]\ge{}&
32\left(1-\frac1{2N}\right)^2
\int\frac{r^4}{U}|w|^2
+\frac{32N-16}{Nd}\|w\|^2\\
&+c_{\chi,M_0}\|w\|^2-C_{\chi,M_0}h^{1/2}.
\end{aligned}
}
\tag{6}
$$

Thus the actual nonvanishing diffuse packet cannot asymptotically saturate the scalar Hardy bound at its natural scale. This is a constraint on the complete physical packet, obtained from its already established large fermion Casimir. The signed angular term in (5) remains; neither (5) nor (6) is a positive lower bound for the full Hamiltonian. These are fifty-first-batch direct derivations, pending independent review. No new external source or numerical calculation is used.

## Physical Gauss cancellation

Keep the [Cartesian Clifford convention](core-potential-frame-frequency.md#convention):

$$
\begin{gathered}
A_a=\operatorname{ad}_{T_a},\qquad
(A_a)_{bc}=-f_{abc},\qquad
\mathcal J(M)=-\frac i4c^{\mathsf T}Mc,\\
[\,\mathcal J(M),c(\xi)\,]=-ic(M\xi),\qquad
G_a=\mathcal J(A_a\otimes I_{16}),\\
D_a=\sum_i[y_i,\partial_i]_{\mathfrak g}^a,\qquad
C_\alpha^3=\sum_a c_{a\alpha}G_a.
\end{gathered}
\tag{7}
$$

The superscript on $C_\alpha^3$ denotes the cubic Clifford expression. To fix the Gauss sign explicitly, the spin lift of $R=\exp(tA_a)$ is $\exp(itG_a)$, since it sends $c(\xi)$ to $c(R\xi)$. Its action on sections is $z(y)\mapsto\exp(itG_a)z(R^{-1}y)$. Physical invariance therefore gives

$$
D_a z=iG_a z.
\tag{8}
$$

Put $\Gamma_{a,ki,\alpha}=c(e_a\otimes\gamma^{ki}e_\alpha)$ and define the skew-symmetric horizontal operator

$$
H_\alpha=h\sum_{a,k<i}\Gamma_{a,ki,\alpha}\mathscr C_{a,ki}.
\tag{9}
$$

The exact gamma decomposition of $AE(\partial)$ is the Gauss divergence plus the curl bivector. Consequently, on physical inputs,

$$
\begin{aligned}
\mathscr P_{A,\alpha}z&=H_\alpha z+ihC_\alpha^3z,\\
[Q_\alpha,\Phi]z&=\delta(H_\alpha+isW_\alpha)z,\\
[Q_\alpha,\Phi+U]z&=\delta H_\alpha z,\\
[Q_\alpha,\Phi+2U]z&=\delta(H_\alpha-isW_\alpha)z,
\qquad W_\alpha=c(E(\nabla v)e_\alpha).
\end{aligned}
\tag{10}
$$

The first charge commutator uses the complete accepted identity $\delta^{-1}[Q_\alpha,\Phi]=\mathscr P_{A,\alpha}-ihC_\alpha^3+ic(ABe_\alpha)$ and $AB=sE(\nabla v)$. Also $[Q_\alpha,U]=-ihs^2W_\alpha$. Thus the cubic term is canceled by Gauss before estimating any of its norms. Each combined operator in (10) preserves physicality; no individual scalar curl is asserted to do so.

## Exact signed correction

The cubic Clifford operators obey two useful complete-row identities:

$$
\sum_\alpha\{\Gamma_{a,ki,\alpha},C_\alpha^3\}=0,
\qquad
\sum_\alpha(C_\alpha^3)^2=18\mathcal C_F.
\tag{11}
$$

For the first, the CAR contribution has the diagonal entry $\gamma^{ki}_{\alpha\alpha}=0$. In the remaining term, the coefficient is antisymmetric in the two color slots and antisymmetric in the two spinor slots. It is therefore symmetric under exchange of the complete Clifford slots and has zero trace, so its Clifford contraction vanishes. The second identity follows by summing the established formula $(C_\alpha^3)^2=\mathcal C_F+2\sum_aG_a^{(\alpha)}G_a$ over all sixteen labels.

The cross term between $H_\alpha z$ and $ihC_\alpha^3z$ cancels after the label sum. Combining (11) with the complete [scalarization identity](core-curl-coercivity.md#exact-scalarization) gives

$$
\begin{aligned}
\sum_\alpha\|\mathscr P_{A,\alpha}z\|^2
&=\sum_\alpha\|H_\alpha z\|^2+18h^2\mathcal C_F[z],\\
\sum_\alpha\|H_\alpha z\|^2
&=16\mathcal H[z]-2h^2\mathcal C_F[z]-14h^2\mathscr S[z],\\
\mathscr S[z]
&=\sum_j\langle z,[\mathcal J(A),F_j]\partial_jz\rangle.
\end{aligned}
\tag{12}
$$

The last form is real. It has the further exact decomposition

$$
\boxed{
\begin{aligned}
\mathscr S[z]&=\mathcal C_F[z]+\langle z,\mathscr A z\rangle,\\
\mathscr A
&=-i\sum_{k<i,a,b}
\mathcal J(\{A_a,A_b\}\otimes\gamma^{ki})
\bigl(y_k^b\partial_{i,a}-y_i^b\partial_{k,a}\bigr).
\end{aligned}
}
\tag{13}
$$

Indeed the equal-spatial-index part of $-i\sum_j\mathcal J([A,A_j])\partial_j$ is $-i\sum_aG_aD_a$, which becomes $\mathcal C_F$ by (8). The other spatial pairs give (13). All coefficient divergences vanish. Thus $\mathscr A$ is a real quadratic form of an actual symmetric first-order angular operator, rather than a constant Casimir or an omitted scalar error.

For completeness the full force partner in (10) also has a closed finite coefficient. If

$$
K_y=\sum_{k<i}\operatorname{ad}_{[y_k,y_i]_{\mathfrak g}}\otimes\gamma^{ki},
$$

then

$$
\begin{aligned}
\sum_\alpha\|(H_\alpha+isW_\alpha)z\|^2
={}&\sum_\alpha\|H_\alpha z\|^2
+16s^2\||\nabla v|z\|^2+\langle z,\Omega z\rangle,\\
\Omega={}&-ihs\,c^{\mathsf T}
\left[-8A^3+\frac52(AK_y+K_yA)-A(\nabla v)\right]c.
\end{aligned}
\tag{14}
$$

The first-order force cross term cancels by spin trace. Its remaining coefficient is obtained from the Hessian lift

$$
\sum_jE_j(\partial_jE(\nabla v))^{\mathsf T}
=-8A^2+5K_y.
\tag{15}
$$

For example, differentiate $E(\nabla v)=-A^2E/2$ and use the finite gamma contractions already recorded in [the complete derivative tensor](core-force-packet.md#complete-derivative-tensor). Removing the Gauss column subtracts $A(\nabla v)$, and taking the skew part yields (14). In particular the force multiplier retains its sign and every coefficient derivative.

## Signed physical balance

Set $\mathsf M=\Phi+U$. Since $\mathsf M$ commutes with the Hamiltonian potential, its double commutator is

$$
[\mathsf M,[L,\mathsf M]]
=2h^2\sum_j(\partial_j\mathsf M)^2
-2h^2\delta^2\sum_j[\mathcal J(A),F_j]\partial_j.
\tag{16}
$$

The scalar $\Delta U$ commutes with $\mathsf M$, so no zeroth-order matrix commutator is missing. Apply the physical positive-double-commutator identity to $[Q_\alpha,\mathsf M]=\delta H_\alpha$, and define

$$
\mathcal E[z]
=\delta^{-1}\sum_\alpha
\operatorname{Re}\langle Q_\alpha z,[\mathsf M,H_\alpha]z\rangle.
\tag{17}
$$

After summing the sixteen labels, (16) gives

$$
\sum_\alpha\|H_\alpha z\|^2
=16\sum_j\|(hF_j+s\partial_jv)z\|^2
-16h^2\mathscr S[z]-\mathcal E[z].
\tag{18}
$$

Equate (18) with (12), and insert (13). The fermion color Casimir cancels exactly, proving (3). No angular compression, discarded charge image or separate orbital-energy inequality enters this cancellation.

To bound the remainder on the fixed small-frequency support, Jacobi gives the exact identity

$$
[\mathsf M,H_\alpha]
=\delta^{-1}[\Phi,[Q_\alpha,\Phi]]+2[U,H_\alpha],
\qquad
[U,H_\alpha]=-hs^2c(AE(\nabla v)e_\alpha).
\tag{19}
$$

Use the [balanced second commutator](core-balanced-kinetic.md#frequency-dependent-double-commutator) with $a=M/s$. Since $a\sqrt N$ is bounded for fixed $M$, its first term in (19) has norm at most $C_{\rho,M}\delta(n+\sqrt e)$. The [balanced force bound](core-balanced-force.md) gives

$$
\|[U,H_\alpha]z\|
\le ha\|\,|\nabla U|z\|
\le C_{\rho,M}(h/s)(n+\sqrt e).
\tag{20}
$$

Here $h/s=\delta/s^2$. Thus $[\mathsf M,H_\alpha]z$ has norm at most $C_{\rho,M}\delta(n+\sqrt e)$, and the physical charge form proves (4). Only the original input has a frequency support condition.

For the actual observation in (5), take a unit $u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L)$ with $\varepsilon\le C_0h^{5/3}$, and let $L$ be the actual global physical operator or its native full Dirichlet realization. The fixed real $\chi$ is supported in $r_-<r<r_+$, strictly inside the Dirichlet domain when applicable; $M_0\ge2$ is fixed and $\beta$ is the accepted cutoff supported in $[0,2]$. Thus the Cartesian frequency bound is $s\mu(y)\le2r_+M_0$. The accepted scalar cutoff product estimate is $q_L[w]=O_{\chi,M_0}(h^{3/2})$. Multiplying (3) by $s^2$, using $s^2\sum_j\|(hF_j+s\partial_jv)w\|^2=\|\nabla\mathsf M\,w\|^2$, gives (5). The error is $O(h^{1/4}\|w\|+h)$ because $s^2\asymp h^{-1/2}$.

## Quantitative Gauss obstruction

The following argument controls the Hardy alignment defect without differentiating that defect in a norm. Let $I=(k,i)$ run over the thirty-six spatial pairs, let $f_{aI}(y)$ be any real smooth scalar coefficients, and put

$$
T_{aI}=\mathscr C_{aI}+f_{aI},
\qquad
E_T[z]=\sum_{a,I}\|T_{aI}z\|^2,\qquad
E_f[z]=\sum_{a,I}\|f_{aI}z\|^2.
\tag{21}
$$

For every compact smooth physical $z$,

$$
\boxed{
\mathcal C_F[z]
\le\frac94E_T[z]+\frac92\sqrt{E_f[z]E_T[z]}.
}
\tag{22}
$$

First, the same-plane brackets satisfy

$$
\sum_I[\mathscr C_{aI},\mathscr C_{bI}]
=8f_{abc}D_c.
\tag{23}
$$

A curl is the linear field with the symmetric coefficient matrix $J_{ki}\otimes A_a$, where $J_{ki}$ is the real spatial rotation matrix. Taking a vector-field bracket reverses the constant-matrix commutator. Since $J_{ki}^2$ is minus the projection onto its two spatial slots, summing over the pairs counts each slot eight times and proves (23).

The addition of the real scalar coefficients in (21) adds only a real multiplication operator to (23). Pair the resulting bracket with $G_cz$, contract with $f_{abc}$ and take its imaginary part. This scalar curvature disappears because $\langle G_cz,z\rangle$ is real. The physical part gives $16N\mathcal C_F[z]$.

To control the other side, define the Hermitian operator on the adjoint color index tensored with the full fermion module by

$$
\mathbb B_{ab}=i\sum_cf_{abc}G_c.
\tag{24}
$$

It has the dimension-uniform rank-power bound

$$
\boxed{\|\mathbb B\|\le18N.}
\tag{25}
$$

Here is an elementary representation proof. The fermion module has highest weights $\lambda$ dominated by $16\varrho$, as established in the [complete color coefficient calculation](core-potential-frame-frequency.md#exact-charge-commutator). If $\nu$ occurs in $\mathrm{adj}\otimes V_\lambda$, then $\nu\preceq\lambda+\theta$, where $\theta$ is the highest root. Self-duality of the adjoint and tensor-product reciprocity also give $\lambda\preceq\nu+\theta$. Casimir monotonicity between dominant weights implies that the eigenvalue

$$
\frac{C(\nu)-C(\lambda)-2N}{2}
$$

of $\mathbb B$ lies between $-(\nu,\theta)-2N$ and $(\lambda,\theta)$. Since $\theta$ is dominant, $(\lambda,\theta)\le16(N-1)$ and $(\nu,\theta)\le16(N-1)+2$. The resulting interval is contained in $[-18N,16N]$. This uses the actual finite fermion representation; a Cauchy–Schwarz bound using only its maximal Casimir would lose an extra power of $N$.

For clarity, take the inner product linear in its second argument and write $u_{aI}=T_{aI}z$, $v_{aI}=f_{aI}z$. Each $T_{aI}$ commutes with the constant fermion generators and has adjoint $-\mathscr C_{aI}+f_{aI}=-T_{aI}+2f_{aI}$. Integration by parts in the bracket pairing gives the exact identity

$$
16N\mathcal C_F[z]
=2\sum_I\langle u_I,\mathbb B u_I\rangle
-4\operatorname{Re}\sum_I\langle v_I,\mathbb B u_I\rangle.
\tag{26}
$$

Equations (25)–(26) prove (22). The argument never applies a physical charge identity to $G_cz$ or to an individual curl output.

Equivalently, solving the quadratic inequality for $\sqrt{E_T}$ gives

$$
\boxed{
E_T[z]\ge
\left(\sqrt{E_f[z]+\frac49\mathcal C_F[z]}-\sqrt{E_f[z]}\right)^2.
}
\tag{27}
$$

## Completed Hardy square

Let $\kappa=4N-2$, $c_{aI}=[y_k,y_i]_{\mathfrak g}^a$, and use the real Hardy coefficient

$$
f_{aI}=\frac{\kappa r^2}{v}c_{aI}.
\tag{28}
$$

The exact completion underlying the accepted Hardy inequality has the retained defect

$$
\begin{aligned}
s^2\mathcal H[z]={}&
\mathcal W[z]+\frac{32N-16}{Nd}\|z\|^2+\mathcal D[z]+\mathcal R[z],\\
\mathcal W[z]={}&32\left(1-\frac1{2N}\right)^2
\int\frac{r^4}{U}|z|^2,\\
\mathcal D[z]={}&h^2s^2E_T[z],\\
\mathcal R[z]={}&h^2s^2\kappa\int
\frac{r^2(8r^2v-|\nabla v|^2)}{v^2}|z|^2\ge0.
\end{aligned}
\tag{29}
$$

No new proof of the scalar Hardy bound is needed: (29) retains the exact completed square and the nonnegative force-bound slack before they were discarded there. The coefficient norm satisfies $h^2s^2E_f[z]=\mathcal W[z]$. Consequently (27) yields the precise physical strengthening

$$
\boxed{
\mathcal D[z]\ge
\left(
\sqrt{\mathcal W[z]+\frac49h^2s^2\mathcal C_F[z]}
-\sqrt{\mathcal W[z]}
\right)^2.
}
\tag{30}
$$

All singular coefficients in (28) are handled with $v+\epsilon$ first. The accepted inverse-potential bound makes $f z$ square integrable; dominated form convergence and then (22) give (29)–(30). The remainder in (29) is controlled by the same integral, because $0\le|\nabla v|^2\le8r^2v$.

For the actual observation $w$ from (5), the two accepted input estimates are

$$
\begin{aligned}
\mathcal W[w]
&\le C_{\chi,M_0}(n^2+h^{1/4}n+h),\\
h^2s^2\mathcal C_F[w]
&\ge c_{\chi,M_0}n^2-C_{\chi,M_0}h,
\qquad n=\|w\|.
\end{aligned}
\tag{31}
$$

The first is the [actual inverse-potential observation](core-diffuse-algebra.md#actual-diffuse-observation). The second is the [actual orbital-cost consequence](core-balanced-kinetic.md#orbital-cost-of-the-actual-observed-packet), obtained there from the complete Yukawa expectation and physical Gauss. Neither assumes that $n$ is bounded below.

Apply Young's inequality to the scaled form of (22), choosing its coefficient so that the $\mathcal W$ term absorbs at most half the positive $n^2$ coefficient in (31). Since $h^{1/4}n\le(n^2+h^{1/2})/2$, this gives

$$
\boxed{
\mathcal D[w]\ge c'_{\chi,M_0}n^2-C'_{\chi,M_0}h^{1/2}.
}
\tag{32}
$$

Equation (6) now follows from (29). If $\liminf_N\|w\|>0$, the normalized scalar Hardy alignment defect stays bounded away from zero. This quantitative conclusion is stronger than the qualitative statement that exact alignment would force a color singlet; the absolute inequality (32) remains valid when the observed norm tends to zero.

Combining (5), (29) and (32) also constrains the actual signed coefficient:

$$
\begin{aligned}
&\|\nabla(\Phi+U)w\|^2
-\frac{h^2s^2}{8}\langle w,\mathscr A w\rangle
-\mathcal W[w]-\frac{32N-16}{Nd}n^2\\
&\hspace{1cm}=\mathcal D[w]+\mathcal R[w]
+O_{\chi,M_0}(h^{1/4}n+h),
\end{aligned}
\tag{33}
$$

whose right side has a positive lower limit whenever $n$ has one. The orbit energy and curl energy have not been added as independent ordinary kinetic terms.

## Domain and remaining question

The charge and commutator identities begin on compact smooth physical sections. On the fixed frequency and radius support, their first-order expressions extend continuously to the physical form domain using the already established compact approximation and the bounds in (19)–(20). The bracket argument is an ambient integration by parts on the same input; it does not impose a domain condition on a differentiated output. Approximation with real regularized coefficients proves the Hardy application. The same reasoning applies to the native Dirichlet form with the stated interior cutoff. No charge is assumed to preserve a Dirichlet spectral interval.

The correction $\mathscr A$ in (13) is not reduced to a constant Casimir by these identities. At the principal-symbol level, its color-symmetric spatial-bivector coefficient can be nonzero even when the Gauss and scalar curl symbols vanish. For example, in $\mathfrak{su}(2)$ take $y_1=T_1$, $y_2=T_2$, $p_1=T_1$, $p_2=-T_2$ and all other slots zero. Both scalar symbols vanish, whereas the corresponding commutator of one-particle symbols contains $-2\{A_1,A_2\}\otimes\gamma^{12}\ne0$. This example is an algebraic limitation of a proposed symbol closure, not a physical low-state construction.

The new actual restriction rules out scalar Hardy saturation and retains the complete signed fermion coupling in a quantitative equality. A full gap or channel count still needs additional control of that signed angular coupling, or a comparison with a suitable constrained vector-valued form. The result does not assert nonvanishing diffuse observation, ordinary kinetic additivity, an invariant-block reduction, or a decision of the original positive point-spectrum problem.

## Fifty-second-batch continuation

The [actual angular-response theorem](core-diffuse-angular-response.md) places the signed angular term in the complete multiplier family $\Phi+tU$. Radial projection expresses its sum with the color Casimir as a transverse gradient response minus a charge response, with the exact optimized force denominator retained. A positive curl decomposition and the actual constraint-image floor $q_L[(\Phi+2U)w]\ge ch^2\|w\|^2-Ch^{9/4}$ follow. The surviving transverse response remains uncontrolled at the level needed for a Hamiltonian gap or sector count.
