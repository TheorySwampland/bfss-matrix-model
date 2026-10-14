# SU(4) double-singleton form

Date: 2026-10-14. Batch: 043. Status: an actual local \(2+1+1\) common physical form and fixed-vacuum Schur reduction, including the triangle interaction and an unrestricted SU(2) child. The deduction is new and awaits independent review. The [entry](../ENTRY.md) was read in full. Global overlap and Fredholm assembly are separate.

## Result

Let the three coarse blocks have sizes \(2,1,1\), labeled \(A,B,C\). Their centers obey

$$
2c_A+c_B+c_C=0,\qquad
\rho^2=2|c_A|^2+|c_B|^2+|c_C|^2,\qquad
\min_{a\ne b}|c_a-c_b|\ge\delta\rho.
\tag{1}
$$

Here \(\delta>0\) is fixed. Denote the complete traceless SU(2) child in block \(A\) by \(B_{\rm ch}\). Work on the local tube

$$
\rho>R_0,\qquad
|B_{\rm ch}|<\epsilon\delta\rho,\qquad
|Y|<K,
\tag{2}
$$

with fixed fast width \(K\), sufficiently small \(\epsilon\), and the inherited full gauge action. The child has no fixed absolute cutoff, occupation cutoff, or angular restriction.

There is an explicit normal-bundle coordinate prescription for the local deformation. In the scalar normal identification defined below, it is

$$
(\mathbf c,B_{\rm ch},y)
\longmapsto
(e^s\mathbf c,\Phi_s^{(2)}B_{\rm ch},e^{-s/2}y).
\tag{3}
$$

Here \(\Phi_s^{(2)}\) is the established [ungauged SU(2) balanced map](su2-ungauged-balanced-form.md). The pullback of the actual physical SU(4) form, including its orbit density, has a holomorphic common closed sectorial domain \(\mathcal V\) and satisfies

$$
|q_s[u]-q_0[u]|
\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr).
\tag{4}
$$

Its reference graph uses the ungauged child, the complete horizontal center kinetic form, and the full positive frozen external form:

$$
q_{\rm ref}=q_2^{\rm ung}+t_{\rm cen}^{\rm hor}+q_{\rm ext}.
\tag{5}
$$

The center base has dimension \(18\); in fixed mass-normalized coordinates its retained kinetic form is
\(T_{\rm cen}=-\tfrac12\Delta_{\mathbb R^{18}}\).

On a slow annulus \(R<\rho<2R\), with nested collars understood, fix the real even covariant fast Gaussian and an interior even fast cutoff. Let \(J\) embed its retained coefficient, \(P=JJ^*\), and \(Q=1-P\). Then \(P\mathcal V\subset\mathcal V\), the actual \(Q\)-form has a fixed-energy inverse with Hilbert norm \(O(R^{-1})\), and its Schur form is

$$
\boxed{
S_{i\theta}(z)
=H_2^{\rm phys}(i\theta)
+e^{-2i\theta}T_{\rm cen}-z
+V_{R,\theta}(z),\qquad
\|V_{R,\theta}(z)\|_{\mathcal V_K\to\mathcal V_K^*}
\le C_{\theta,Z}R^{-\beta_\theta}.
}
\tag{6}
$$

Here \(z\) lies in a fixed compact set \(Z\), \(\theta\) is fixed sufficiently small, \(\beta_\theta>0\), and
\(\mathcal V_K\) is the form space of the undeformed physical child plus \(T_{\rm cen}+1\), restricted to the coefficient base in (2). Equation (6) is local; it does not infer invertibility on that Dirichlet cone from a full tensor-model resolvent.

## Coarse-block algebra

Use the real bracket \([U,V]_{\mathbb R}=(UV-VU)/i\). Put

$$
b_i=\operatorname{diag}
(c_{A,i}I_2+B_{{\rm ch},i},c_{B,i},c_{C,i}),
\qquad
F_{{\rm ch},ij}=[B_{{\rm ch},i},B_{{\rm ch},j}]_{\mathbb R},
\qquad
\kappa^2=\sum_{i<j}|F_{{\rm ch},ij}|^2.
\tag{7}
$$

Let \(\mathfrak k_0=\mathfrak s(\mathfrak u(2)\oplus\mathfrak u(1)\oplus\mathfrak u(1))\), and let \(\mathfrak n\) be its trace-orthogonal complement. The external real color space has dimension ten and splits into the \(AB\), \(AC\), and \(BC\) pairs. Its skew operators \(K_i=\operatorname{ad}_{\mathbb R}(b_i)|_{\mathfrak n}\) act as

$$
\begin{aligned}
K_iZ&=-i((c_A-c_B)_iI_2+B_{{\rm ch},i})Z,\\
K_iW&=-i((c_A-c_C)_iI_2+B_{{\rm ch},i})W,\\
K_iz&=-i(c_B-c_C)_iz.
\end{aligned}
\tag{8}
$$

Consequently \([K_i,K_j]\) acts by \(-iF_{{\rm ch},ij}\) on each of the first two pairs and by zero on the last. In particular,

$$
\|K_i\|\le C\rho,\qquad
\|[K_i,K_j]\|\le C\kappa.
\tag{9}
$$

No common spatial direction separating all pairs is selected.

The genuinely new triangle bracket can be displayed explicitly. Write

$$
Y_i=
\begin{pmatrix}
0_2&Z_i&W_i\\
Z_i^\dagger&0&z_i\\
W_i^\dagger&\bar z_i&0
\end{pmatrix}.
\tag{10}
$$

The three upper off-diagonal blocks of \(\Pi_{\mathfrak n}\mathcal F(Y)_{ij}\) are

$$
\begin{aligned}
AB:&\quad-i(W_i\bar z_j-W_j\bar z_i),\\
AC:&\quad-i(Z_iz_j-Z_jz_i),\\
BC:&\quad-i(Z_i^\dagger W_j-Z_j^\dagger W_i).
\end{aligned}
\tag{11}
$$

Thus \([\mathfrak n,\mathfrak n]\) is not contained in \(\mathfrak k_0\). With
\((J_bY)_{ij}=K_iY_j-K_jY_i\), the exact potential is

$$
\begin{aligned}
V_4(b+Y)
={}&V_{B_{\rm ch}}+\frac12\|J_bY\|^2
+\mathcal C_B(Y)+V_3(b,Y)+V_Y,\\
\mathcal C_B(Y)
={}&\langle\mathcal F(B_{\rm ch}),
                  \Pi_{\mathfrak k_0}\mathcal F(Y)\rangle,\\
V_3(b,Y)
={}&\langle J_bY,\Pi_{\mathfrak n}\mathcal F(Y)\rangle.
\end{aligned}
\tag{12}
$$

The bounds are

$$
|\mathcal C_B(Y)|\le C\kappa|Y|^2,\qquad
|V_3(b,Y)|\le C\rho|Y|^3,\qquad
|V_Y|\le C|Y|^4.
\tag{13}
$$

The Yukawa term splits into the child term, the external term at \(b\), and \(V_F(Y)\). Unlike the binary case, \(V_F(Y)\) can contain a purely external fast-fermion bilinear because of (11). It remains linear in \(Y\).

## True normal frozen form

On \(\mathcal W=\mathbb R^9\otimes\mathfrak n\), define

$$
Lw=(K_iw)_i,\qquad
S=L^*L=-\sum_iK_i^2,\qquad
\Pi_b=I-LS^{-1}L^*,\qquad
N_b=\operatorname{Ran}\Pi_b.
\tag{14}
$$

The gap (1) and small child cone imply

$$
c_\delta\rho^2I\le S\le C_\delta\rho^2I.
\tag{15}
$$

The true normal space \(N_b\) has dimension \(80\) real. Its equation is \(L^*Y=0\). Gram invertibility gives the local normal slice and its smooth coordinate inverse; it does not require an internal child gap.

Let \(P_i\) be the components of the Euclidean momentum on \(N_b\). Then

$$
[P_k^A,Y_j^B]=-i(\Pi_b)_{kj}^{AB},\qquad
(\Pi_b)_{kj}=\delta_{kj}+K_kS^{-1}K_j.
\tag{16}
$$

Define

$$
\widehat E_v
=\theta_f\cdot\sum_iP_i\otimes\gamma^iv
-\theta_f\cdot
\sum_{i<j}(K_iY_j-K_jY_i)\otimes\gamma^{ij}v.
\tag{17}
$$

The nonnegative average is

$$
H_{\rm ext}
=\frac1{16}\sum_\alpha\widehat E_\alpha^2
=T_{N_b}+\frac12\|J_bY\|^2+\widetilde M_N.
\tag{18}
$$

Using (16) in the Clifford contraction gives the exact finite matrix discrepancy

$$
\widetilde M_N-V_{F,f}
=-\frac i{16}\theta_f^T
\left[
\sum_{k,i<j}
K_kS^{-1}[K_i,K_j]\otimes\gamma^k\gamma^{ij}
\right]\theta_f.
\tag{19}
$$

Only the skew part contributes. Hence

$$
\|\widetilde M_N-V_{F,f}\|\le C_\delta\kappa/\rho,
\qquad
T_{N_b}+\rho^2|Y|^2\le C_\delta(H_{\rm ext}+\rho).
\tag{20}
$$

The second estimate follows first at the scalar centers, where every pair has frequency at least \(\delta\rho\), and then by the small finite-matrix perturbation in \(B_{\rm ch}/\rho\). Positivity in (18) holds before imposing the residual gauge constraint.

## Scalar normal identification

The bundle \(N_b\) depends on the child. Its covariant child derivative cannot be silently identified with the independent ungauged child derivative.

Let \(N_C\) and \(\Pi_C\) denote (14) at \(B_{\rm ch}=0\). The projections are uniformly close. Define the canonical isometry

$$
T_b=
\Pi_b|_{N_C}
\left[(\Pi_C\Pi_b\Pi_C)|_{N_C}\right]^{-1/2}
:N_C\longrightarrow N_b.
\tag{21}
$$

Write \(Y=T_by\). This has unit fiber Jacobian and is gauge and Spin(9) covariant. The reference fast bundle \(N_C\) depends only on the centers, so the child derivative in these coordinates is the ordinary Cartesian child derivative with an arbitrary fast spectator.

Finite parameter derivatives satisfy

$$
\|T_b-I\|\le C_\delta|B_{\rm ch}|/\rho,\qquad
\|\partial_bT_b\|\le C_\delta/\rho,\qquad
T_{\lambda b}=T_b\quad(\lambda>0).
\tag{22}
$$

The pullback of the true normal connection differs from the reference center connection and the ordinary child derivative by
\(\Gamma_b y\cdot p_y\), with \(\Gamma_b=O_\delta(\rho^{-1})\) skew on the fast fiber. This is retained as a kinetic remainder below.

## Actual finite-fast differential

Choose the isometric orbit frame \(V=LS^{-1/2}\). With signs of the gauge coordinate fixed consistently, split \([Y,w]_{\mathbb R}\) into

$$
\mathcal A_0w=\Pi_{\mathfrak k_0}[Y,w]_{\mathbb R},\qquad
\mathsf D_Yw=\Pi_b\Pi_{\mathfrak n}[Y,w]_{\mathbb R},\qquad
\mathcal A_\ell w=V^*\Pi_{\mathfrak n}[Y,w]_{\mathbb R}.
\tag{23}
$$

All three have norm \(O(a)\), where \(a=|Y|\). Differentiating \(L^*Y=0\) gives the orbit component of a slow variation,

$$
C_\ell\,\delta b=-S^{-1/2}(dL[\delta b])^*Y,
\qquad \|C_\ell\|\le C_\delta a/\rho.
\tag{24}
$$

In a local orthonormal normal frame the exact differential matrix is

$$
\begin{pmatrix}
I&0&\mathcal A_0\\
C_t&I&\mathsf D_Y\\
C_\ell&0&S^{1/2}+\mathcal A_\ell
\end{pmatrix}.
\tag{25}
$$

Here \(C_t\) is the metric normal connection. Thus, with the horizontal momentum \(p_h=p_b-C_t^*p_y\), the exact ambient momenta on a physical state are

$$
\begin{aligned}
\xi_t&=p_y,\\
\xi_\ell&=\mathsf H^{-*}
(S_f-\mathcal A_0^*p_h-\mathsf D_Y^*p_y),\\
\xi_s&=p_h-C_\ell^*\xi_\ell,\qquad
\mathsf H=S^{1/2}+\mathcal A_\ell-C_\ell\mathcal A_0.
\end{aligned}
\tag{26}
$$

The multiplier \(S_f\) is the actual finite fermionic cross-block Gauss generator. Residual child orbital derivatives remain in \(p_h\), not in \(S_f\).

Since \(\mathsf H^{-1}=O_\delta(\rho^{-1})\), expansion of the positive squares relative to \(|p_h|^2+|p_y|^2\) gives principal errors \(O_\delta(a^2/\rho^2)\) in every block. The spin first-order coefficients are \(O_\delta(a/\rho^2)\), and the spin square is \(O_\delta(\rho^{-2})\). The new linear \(\mathcal A_\ell\) changes the inverse orbit block but does not by itself create a linear fast principal metric term.

The exact orbit density is

$$
j=|\det_{\mathbb R}\mathsf H|.
\tag{27}
$$

Its first logarithmic derivatives are \(O_{\delta,K}(\rho^{-1})\), and its second derivatives are \(O_{\delta,K}(\rho^{-2})\). Integrating the half-density cross term by parts gives an \(O_{\delta,K}(\rho^{-2})\) scalar form. The coarse first-derivative bound suffices; no separate unbounded fast first-order density term is estimated.

In the scalar normal identification (21), the additional connection \(\Gamma_b y\cdot p_y\) has raw slow-fast coefficient \(O_\delta(a/\rho)\). Thus the actual kinetic remainder has the safe bound

$$
|\mathcal E_{\rm kin}[u]|
\le C_{\delta,K}\int
\rho^{-1}(T_{B_{\rm ch}}+t_{\rm cen}^{\rm hor}+T_y)[u]
+C_{\delta,K}\|u\|^2.
\tag{28}
$$

This step explicitly restores the independent ungauged child in the reference form.

## Actual charge graph and common form

The complete ungauged child satisfies

$$
q_2^{\rm ung}=T_{B_{\rm ch}}+V_{B_{\rm ch}}+V_{F,2}
=\frac1{16}\sum_\alpha\|Q_{2,\alpha}\,\cdot\,\|^2\ge0,
\qquad
\|V_{F,2}\|\le C|B_{\rm ch}|.
\tag{29}
$$

Since \(\rho\) depends only on centers, it commutes with these child charges. For \(p\ge1\),

$$
\int\rho^{-p}(T_{B_{\rm ch}}+V_{B_{\rm ch}})[u]
\le R_0^{-p}q_2^{\rm ung}[u]
+C\epsilon\delta R_0^{1-p}\|u\|^2.
\tag{30}
$$

Together with (20), this controls (28). The potential corrections satisfy

$$
\begin{aligned}
|\mathcal C_B|
&\le C_\delta(\kappa/\rho^2)H_{\rm ext}
+C_\delta\kappa/\rho,\\
|V_3|
&\le C_{\delta}K\rho^{-1}H_{\rm ext}
+C_\delta K
\qquad (|Y|\le K).
\end{aligned}
\tag{31}
$$

The first leading coefficient is at most \(C_\delta\epsilon^2\). The remaining curvature multiplier uses (30), for example
\(\kappa/\rho\le C(V_{B_{\rm ch}}+1)/\rho\).
Both \(V_Y\) and \(V_F(Y)\) are bounded on the fixed tube. Consequently

$$
|q_0[u]-q_{\rm ref}[u]|
\le
\left(C_\delta\epsilon^2+\frac{C_{\delta,K}}{R_0}\right)
q_{\rm ref}[u]+C_{\delta,K,\epsilon}\|u\|^2.
\tag{32}
$$

Choose \(\epsilon\) and then \(R_0\) so the relative coefficient is less than \(1/2\).

All identities begin on the compact physical core with its exact density. The actual physical charge identity is

$$
q_0[u]=\frac1{16}\sum_\alpha\|Q_{4,\alpha}u\|^2.
\tag{33}
$$

Thus completion in \(q_{\rm ref}+\|\cdot\|^2\) is exactly the local Dirichlet physical charge graph, equivalently the actual shifted form domain. No projection to a child singlet is made before this completion.

For (3), set \(b_s=e^sC+\Phi_s^{(2)}B_{\rm ch}\). In the true normal fibers the same map is

$$
Y_s=e^{-s/2}T_{b_s}T_b^*Y.
\tag{34}
$$

The bounded child correction
\(\Phi_s^{(2)}B_{\rm ch}=e^sB_{\rm ch}+\delta_s(B_{\rm ch})\)
gives \(T_{b_s}-T_b=O_{\delta}(|s|/\rho)\). Formula (3) is an exact product coordinate map in (21), so its slow leading term is the actual ungauged child pullback plus \(e^{-2s}t_{\rm cen}^{\rm hor}\).

Uniform slow scaling leaves \(\Pi_b,T_b\) unchanged and gives the exact factor \(e^s\) on (18). The bounded correction \(\delta_s\) changes it by a form bounded by
\(C|s|(\rho^{-1}q_{\rm ext}+\|\cdot\|^2)\). Under uniform scaling the curvature, cubic, and quartic terms have factors \(e^s,e^{-s/2},e^{-2s}\), respectively. Their bounded recursive increments obey the estimates in (30)--(31).

The metric, connection, and density coefficients in (22)--(28) have uniform holomorphic parameter derivatives on a fixed small disk. Their anchored differences have the same weighted bounds multiplied by \(|s|\). The inverse and square roots are continued from the real matrices using transpose, not complex conjugation. The child common-form estimate and (32) therefore prove (4) on the core and then on its completion. The relative perturbation is small for a fixed small parameter disk, proving a common closed sectorial form. For real \(s\), it is the exact physical coordinate pullback between the tube and its image collar.

The individual complex charges require a separate first-order estimate. Let
\(\widetilde Q_{2,\alpha}(s)\) denote the actual half-density pullback of the ungauged child charge, continued coefficientwise from real \(s\). On the inner principal-axis chart of the [ungauged child construction](su2-ungauged-balanced-form.md), its fast linear part is exactly \(e^{s/2}E_{2,\alpha}\): both the normal momentum and the linear bracket \(rZ\) have this factor. The same Clifford contraction as in (17)--(18), now at a commuting rank-one SU(2) background, gives

$$
q_f[u]=\frac1{16}\sum_\alpha\|E_{2,\alpha}u\|^2.
\tag{34a}
$$

The remaining first-order part involves only the full radial and both horizontal angular covectors. The uniformly bounded inverse angular matrix \(B(e^{-3s/2}Z/r)\) controls it by \(t_{\rm base}^{1/2}\); the quadratic bracket in \(Z\) and the half-density multipliers are bounded on the fixed-width tube. The exact inner identity
\(q_2^{\rm ung}=t_{\rm base}+q_f+\text{bounded}\)
therefore bounds each \(\widetilde Q_{2,\alpha}(s)\) there. On the outer and transition support, the child estimate
\(T_B+V_B\le C(q_2^{\rm ung}+C\|\cdot\|^2)\)
applies. The inverse differential is uniformly bounded, and the bounded correction in the child map gives directly
\(|\mathcal F(\Phi_s^{(2)}B)|\le C(|\mathcal F(B)|+|B|+1)\); the same outer potential estimate controls its right side. A smooth invariant partition has uniformly bounded charge commutators, so the two estimates combine to give, on a fixed complex disk,

$$
\sup_{|s|<s_1}\sum_\alpha
\|\widetilde Q_{2,\alpha}(s)u\|^2
\le C\bigl(q_2^{\rm ung}[u]+C\|u\|^2\bigr).
\tag{34b}
$$

This proof retains the entire color angular covector and works after tensoring with every spectator Hilbert space. In particular, (34b) is a charge estimate independent of the child common-form holomorphy.

Write \(Q_{{\rm ch},\alpha}(s)=e^s\widetilde Q_{2,\alpha}(s)\), and let \(C_\alpha\) be the complete horizontal center charge. In the scalar normal identification, direct substitution of (26) into the actual SU(4) charge gives

$$
Q_{4,\alpha}(s)
=e^{-s}Q_{{\rm ch},\alpha}(s)
+e^{-s}C_\alpha
+e^{s/2}\widehat E_\alpha
+\mathcal R_\alpha(s).
\tag{34c}
$$

The normalization of \(Q_{{\rm ch},\alpha}(s)\) in this formula only extracts the displayed scalar factor; its contribution is the complete actual child pullback. The center charge is bounded by \((t_{\rm cen}^{\rm hor})^{1/2}\), and (18) bounds each \(\widehat E_\alpha\) by \(4q_{\rm ext}^{1/2}\). The remainder contains the orbit and normal-connection terms in (26), the orbit half-density multiplier, and the quadratic bracket \(\mathcal F(Y)\), including its triangle component. The first-order coefficients are bounded by \(C_{\delta,K}\rho^{-1}\), and the last multiplier is bounded by \(C_{\delta,K}\). The deviation from exact uniform scaling in the frozen external charge is more explicitly

$$
\|(\widehat E_\alpha(s)-e^{s/2}\widehat E_\alpha)u\|
\le C_\delta|s|\bigl(
\|\rho^{-1}p_yu\|+\|Yu\|\bigr).
\tag{34d}
$$

Indeed \(K(b_s)-e^sK(b)=O(|s|)\) and
\(T_{b_s}-T_b=O(|s|/\rho)\). Their derivative coefficients are consequently \(O(|s|/\rho)\), while their linear fast multipliers are \(O(|s|)Y\). The slow derivatives of these identifications enter the already displayed connection remainder. Uniform bounds for the inverse child differential preserve all of these weights after its pullback.

With \(p_B\), \(p_{\rm cen}^{\rm hor}\), and \(p_y\) denoting the undeformed reference covectors, the resulting bound on the core is

$$
\begin{aligned}
\sum_\alpha\|\mathcal R_\alpha(s)u\|^2
&\le C_{\delta,K}\bigl(
\|\rho^{-1}p_Bu\|^2
+\|\rho^{-1}p_{\rm cen}^{\rm hor}u\|^2
+\|\rho^{-1}p_yu\|^2+\|Yu\|^2+\|u\|^2\bigr),\\
\|\rho^{-1}p_yu\|^2+\|Yu\|^2
&\le C_\delta\bigl(R_0^{-2}q_{\rm ext}[u]
+R_0^{-1}\|u\|^2\bigr).
\end{aligned}
\tag{34e}
$$

The second line is (20) integrated with weight \(\rho^{-2}\). The child derivative in the first line is controlled by (30) with \(p=2\); the center derivative is controlled by \(R_0^{-2}t_{\rm cen}^{\rm hor}\). Thus (34b)--(34e), followed by (32), prove the required uniform individual-charge graph estimate

$$
\boxed{
\sup_{|s|<s_1}\sum_{\alpha=1}^{16}\|Q_{4,\alpha}(s)u\|^2
\le C\bigl(q_{\rm ref}[u]+C\|u\|^2\bigr)
\le C'\bigl(q_0[u]+C'\|u\|^2\bigr).
}
\tag{34f}
$$

Density of the physical core extends every actual complex charge to a bounded map \(\mathcal V\to L^2\), uniformly on that disk. Its coefficientwise holomorphy on the core and (34f) give a holomorphic operator map on any smaller disk by the Cauchy formula and graph-norm approximation. This conclusion follows from the explicit first-order decomposition, not from (4) or the real identity (33) alone.

## Fixed Gaussian and complement

The normal Gaussian construction can be applied directly to (14), with no single-direction slice or gauge shear. Set

$$
\mathcal D=\sum_iK_i\otimes\gamma^i,\qquad
W=I_9\otimes S^{1/2},\qquad
\Omega=(\Pi_bW\Pi_b)|_{N_b},\qquad
J_F=\mathcal D(-\mathcal D^2)^{-1/2}.
\tag{35}
$$

The bosonic Gaussian has exponent \(-Y^T\Omega Y/2\), and the fermion line is annihilated by
\(\theta_f\cdot(ia-J_Fa)\). The identities

$$
-\mathcal D^2=S\otimes I-\sum_{i<j}[K_i,K_j]\otimes\gamma^{ij},
\qquad
[S^{1/2},K_i]=O_\delta(\kappa)
\tag{36}
$$

give, by the positive Sylvester inverse,

$$
\||\mathcal D|-S^{1/2}\otimes I\|
+\|[W,\Pi_b]\|
\le C_\delta\kappa/\rho.
\tag{37}
$$

As in the explicit [normal fast Gaussian derivation](normal-fast-gaussian-curvature.md), normality cancels \(\sum_iK_iY_i\) in the charge. The resulting section \(\chi\) has

$$
\begin{aligned}
\|\widehat E_\alpha\chi\|_{\mathcal W_\rho^m}
&\le C_{\delta,m}\kappa/\rho^{3/2},\\
\|H_{\rm ext}\chi\|_{\mathcal W_\rho^m}
&\le C_{\delta,m}\kappa/\rho,\\
\langle\chi,H_{\rm ext}\chi\rangle
&\le C_\delta\kappa^2/\rho^3,\qquad
\|\nabla_b\chi\|_{\mathcal W_\rho^m}\le C_{\delta,m}/\rho.
\end{aligned}
\tag{38}
$$

These follow from finite matrices and Gaussian moments, not from a child commuting-variety estimate. The section is exactly covariant, even, and neutral for the full two-dimensional coarse central torus. At a commuting child, the five external root planes have separations \(c_A-c_B\pm\beta\), \(c_A-c_C\pm\beta\), and \(c_B-c_C\); every bosonic \(8|\lambda|\) cancels its fermionic counterpart.

In the scalar normal coordinates, multiply \(\chi\) by an invariant even cutoff supported in \(|y|<K/4\), equal to one on a smaller fixed tube, and normalize. All discarded terms in (38), including finitely many derivatives, are \(O(R^{-m})\) for arbitrarily prescribed \(m\). Denote the cut section again by \(\chi\), and define \(Jf=\chi f\).

The child charge product rule, evenness of \(\chi\), and (38) show that \(J,J^*\) preserve the respective reference form spaces. For the external part one uses explicitly

$$
\int\rho^{-3}\kappa^2|f|^2
\le CR^{-3}q_2^{\rm phys}[f]+C_{\epsilon,\delta}R^{-2}\|f\|^2
\tag{39}
$$

on \(R<\rho<2R\). Thus \(P\mathcal V\subset\mathcal V\). Exact covariance identifies the retained coefficient with the ordinary physical SU(2) child and the two center Clifford factors.

At scalar centers the external occupation gap is at least \(c_\delta\rho\). The frozen coefficients and the Gaussian vary by \(O_\delta(\epsilon)\) on the relative child cone. Choosing \(\epsilon\) sufficiently small gives

$$
q_{\rm ext}[w]\ge c_\delta\|\rho^{1/2}w\|^2,
\qquad w\in Q\mathcal V.
\tag{40}
$$

This is a gap on the complement of the selected approximate line, not a claim that the noncommuting line is an exact kernel. Equations (4), (32), and (40) imply direct small-angle coercivity of the actual complementary form. For \(z\) in a fixed compact set and \(R\) large,

$$
\operatorname{Re}(q_{i\theta}[w]-z\|w\|^2)
\ge c\|w\|_{\mathcal V_Q}^2,\qquad
\|w\|_{\mathcal V_Q}^2\ge cR\|w\|^2.
\tag{41}
$$

Here \(\mathcal V_Q=Q\mathcal V\), with norm from \(q_{\rm ref}\). Lax--Milgram gives the actual complementary form inverse
\(\mathcal R_Q(s,z):\mathcal V_Q^*\to\mathcal V_Q\) with uniformly bounded norm. Its Hilbert realization is \(O(R^{-1})\).

## Real diagonal and mixed form

Let \(k_0=q_2^{\rm phys}+t_{\rm cen}\), and equip the retained coefficient with \(k_0+\|\cdot\|^2\). The elementary unrestricted-child estimate is

$$
\|\nabla f\|^2+\|\kappa f\|^2
\le C_\delta(k_0[f]+R\|f\|^2).
\tag{42}
$$

It follows from the child Yukawa bound and the full ungauged charge identity. It is not the false estimate \(T_B+V_B\lesssim H_2\).

Bosonic parity gives the exact compressions

$$
PV_3P=0,\qquad PV_F(Y)P=0.
\tag{43}
$$

Their mixed fiber norms satisfy

$$
\|V_3\chi\|+\|V_F(Y)\chi\|\le C_\delta R^{-1/2},
\qquad
\|V_Y\chi\|\le C_\delta R^{-2}.
\tag{44}
$$

The curvature and finite discrepancy obey
\(\|\mathcal C_B\chi\|+\|(\widetilde M_N-V_{F,f})\chi\|
\le C_\delta\kappa/R\).
Their diagonal coefficient is small as a child-relative form even without a further cancellation:

$$
\frac{\kappa}{\rho}
\le C\rho^{-3/2}V_{B_{\rm ch}}+C\rho^{-1/2},
\qquad
\int\frac{\kappa}{\rho}|f|^2
\le CR^{-3/2}q_2^{\rm phys}[f]+C_{\delta,\epsilon}R^{-1/2}\|f\|^2.
\tag{45}
$$

The first inequality is Young's inequality; the second uses (30) with \(p=3/2\).

The derivative of the section and the normal connection contribute at most \(CR^{-1}|\nabla f||f|\) to the retained form, plus smaller Gaussian moment terms. Equation (42) bounds these by \(CR^{-1/2}\|f\|_{\mathcal V_K}^2\). The intrinsic finite-fast metric terms have two fast factors and are smaller still. Consequently

$$
|q_0[Jf,Jg]-k_0[f,g]|
\le CR^{-1/2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K}.
\tag{46}
$$

For mixed forms, complementary coercivity supplies both
\(\|w\|\le CR^{-1/2}\|w\|_{\mathcal V_Q}\)
and control of its uncancelled slow and fast kinetic terms. Transfer finite fast derivatives onto the Gaussian bra. Then (38), (42), and (44) show

$$
|q_0[w,Jf]|+|q_0[Jf,w]|
\le CR^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}.
\tag{47}
$$

For example, the curvature or frozen-charge block contributes
\(R^{-3/2}\|w\|_{\mathcal V_Q}\|\kappa f\|\), which is \(O(R^{-1})\) by (42). The cubic block contributes \(R^{-1/2}\|w\|\|f\|\), also \(O(R^{-1})\). For the connection term
\(\Gamma_b y\cdot p_y\), transfer \(y\cdot p_y\) onto the Gaussian when it is initially applied to \(w\); its Gaussian moment is bounded and \(\Gamma_b=O(R^{-1})\). This gives the same bound. Leading child and center terms cancel against \(QJ=0\), leaving only these differentiated-section contributions.

## Fixed-section complex Schur form

For real \(t\), let \(U_t\) be the actual physical pullback of (3) and \(V_t\) the child-plus-center pullback. Set

$$
J_t=U_tJV_t^{-1},\qquad
k_t=q_2^{\rm phys}(t)+e^{-2t}t_{\rm cen}.
\tag{48}
$$

The Gaussian construction is exactly homogeneous under \(b\mapsto\lambda b\), \(y\mapsto\lambda^{-1/2}y\). The bounded child correction changes its dimensionless parameter by \(O(R^{-1})\). In the scalar normal identification,

$$
\|(J_t-J)f\|_{\mathcal V}\le CR^{-1/2}\|f\|_{\mathcal V_K},
\qquad
\|(J_t-J)^*u\|_{\mathcal V_K}\le CR^{-1}\|u\|_{\mathcal V}.
\tag{49}
$$

These follow from the \(O(R^{-1})\) finite oscillator norm and first slow derivative of the section difference, the child charge product rule, and the \(O(R)\) fast energy cost. The cutoff changes only in a remote Gaussian collar.

Real unitary transport of (46)--(47), followed by (49), gives on the fixed \(J,Q\) splitting

$$
\begin{aligned}
|q_t[Jf,Jg]-k_t[f,g]|
&\le CR^{-1/2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K},\\
|q_t[w,Jf]|+|q_t[Jf,w]|
&\le CR^{-1/2}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}.
\end{aligned}
\tag{50}
$$

All fixed-splitting form maps are bounded and holomorphic on the common disk by (4). The two-constants argument for bounded holomorphic form coefficients, given explicitly in [deformed binary Schur reduction](deformed-binary-schur.md#holomorphic-transfer-of-decay), transfers (50) to \(s=i\theta\):

$$
\|E_R(i\theta)\|+\|M_R(i\theta)\|+\|N_R(i\theta)\|
\le C_\theta R^{-\beta_\theta},\qquad
\beta_\theta=
\frac12\left(1-\frac4\pi\arctan\frac{|\theta|}{a}\right)>0,
\tag{51}
$$

for a fixed disk radius \(a\) and \(|\theta|<a\). The two mixed maps are kept separately because they are not adjoints at complex parameter.

The exact form Schur complement is

$$
S_R(s,z)=k_s-z+E_R(s)
-N_R(s)\mathcal R_Q(s,z)M_R(s).
\tag{52}
$$

The inverse in (41) and the decaying maps in (51) prove (6). The construction uses an actual fixed physical form splitting and an actual complementary inverse, not a continuation of a real gap without coercivity.

## Scope

The result covers the local separated \(2+1+1\) region with a complete unbounded SU(2) child. It includes the new triangle cubic term, the purely fast part of \(V_F(Y)\), the nonlinear orbit density, and the normal connection required to identify the independent child. The fixed coarse separation excludes collisions of the three coarse centers; it does not exclude child collisions.

The retained form is the physical child plus the full eighteen-dimensional center kinetic form, with a vanishing local Schur correction. Artificial ratio, angular, annular, and fast boundaries still require the external cutoff and overlap construction. No full-space spectral exclusion, global parametrix, or resolution of the higher-rank point-spectrum assertion is inferred from this local note.
