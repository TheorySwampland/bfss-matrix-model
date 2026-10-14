# SU(3) distorted essential spectrum

Date: 2026-10-14. Batch: 040. Status: new global Fredholm derivation, awaiting independent review. It uses the actual global physical deformation and the companion binary Schur estimates, with their fixed small parameter and cone margins. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Let $H_{3,\theta}=H_3(i\theta)$ be the global operator of [SU(3) cluster-compatible deformation](su3-cluster-compatible-deformation.md), and let $H_{2,\theta}=H_2(i\theta)$ be its actual recursively deformed physical child. Choose the fixed geometric margins and then $0<|\theta|$ sufficiently small for the common-form and binary estimates. Put

$$
a=e^{-2i\theta},\qquad
\Sigma_\theta=\sigma(H_{2,\theta})+a[0,\infty).
\tag{1}
$$

Then

$$
\boxed{
\sigma_{\mathrm{ess,F}}(H_{3,\theta})=\Sigma_\theta.
}
\tag{2}
$$

The set in (1) is closed. Its breakup ray $a[0,\infty)$ is already included through $0\in\sigma(H_{2,\theta})$. Every nonreal child pole contributes its translated ray; none is discarded. Off $\Sigma_\theta$, $H_{3,\theta}-z$ is Fredholm of index zero and its resolvent is meromorphic with finite-rank principal parts.

The exact positive-real exceptional set is

$$
\boxed{
\sigma_{\mathrm{ess,F}}(H_{3,\theta})\cap(0,\infty)
=\mathcal T_2,
\qquad
\mathcal T_2:=\sigma_{\mathrm p}(H_2)\cap(0,\infty).
}
\tag{3}
$$

The set $\mathcal T_2$ is locally finite on $(0,\infty)$; possible accumulation at zero is retained. Formula (2) is a theorem about the actual physical associated operator, with the full child and all angular modes. The proof below supplies the form inverse, cutoff algebra, and lower inclusion needed beyond a formal cluster-spectrum sum.

## Form-space Fredholm criterion

Let $\mathcal Q_3$ be the original physical form domain, with a positive norm $q_3+C\|\cdot\|^2$, and let

$$
T_\theta(z):\mathcal Q_3\longrightarrow\mathcal Q_3^*
$$

denote the bounded form map of $q_{i\theta}-z$. For a sufficiently large $c>0$, $T_\theta(-c)$ is invertible. Write $i:\mathcal Q_3\to\mathcal H_3$ for the inclusion, $j:\mathcal H_3\to\mathcal Q_3^*$ for its pivot adjoint, and

$$
L=T_\theta(-c)^{-1}j.
$$

Then

$$
T_\theta(-c)^{-1}T_\theta(z)
=I_{\mathcal Q_3}-(z+c)Li,\qquad
iL=(H_{3,\theta}+c)^{-1}.
\tag{4}
$$

The bounded $I-AB$/$I-BA$ Fredholm identity shows that $T_\theta(z)$ is Fredholm precisely when $H_{3,\theta}-z:D(H_{3,\theta})\to\mathcal H_3$ is Fredholm, with the same index. No identification of a nonself-adjoint square-root domain is used.

This permits both the parametrix and the singular-sequence argument to be made on the actual common form domain. In particular, a bounded, normalized, weakly null sequence in $\mathcal Q_3$ with $T_\theta(z)u_n\to0$ in $\mathcal Q_3^*$ excludes operator Fredholmness.

## Channel input

The [binary model theorem](su3-binary-model-spectrum.md) proves, for the complete tensor sum

$$
A_\theta=H_{2,\theta}+aK_c,\qquad
K_c=-\frac12\Delta_c,\qquad
\mathcal V_b=L^2_c(\mathcal Q_2)\cap H^1_c(\mathcal H_2),
\tag{5}
$$

that its spectrum and Fredholm essential spectrum equal $\Sigma_\theta$, and that

$$
\|(A_\theta-z)^{-1}\|_{\mathcal V_b^*\to\mathcal V_b}
\le C_{\theta,z},
\qquad z\notin\Sigma_\theta.
\tag{6}
$$

Large center Fourier fibers are controlled by coercivity and the remaining compact parameter interval by resolvent continuity. Thus (6) includes the uniform inverse bound required for a nonnormal child.

The [deformed binary Schur reduction](deformed-binary-schur.md) and [actual complement](deformed-binary-complement.md) give, on a fixed narrow intrinsic binary tube,

$$
X=C(c)+B+Y,\qquad
r=|c|>R,\quad |B|<\epsilon r,\quad |Y|<K,
\tag{7}
$$

an exact normalized real covariant embedding $J_b$, $P_b=J_bJ_b^*$, and $Q_b=1-P_b$. These preserve the local actual physical form domain. Its retained coefficient is the full physical child tensored with the outer-center Clifford factor; the complement still uses the ungauged child with its arbitrary spectator representation.

For a fixed bounded set of $z$, the actual complementary form has inverse

$$
R_{Q,b}(z):\mathcal E_b^*\to\mathcal E_b,
\qquad \|R_{Q,b}(z)\|\le C,
\qquad \|w\|_{\mathcal E_b}^2\ge c\|r^{1/2}w\|^2
\tag{8}
$$

with the last bound understood in the integrated weighted sense. With both mixed forms kept separately, the local block form is

$$
\begin{pmatrix}
A_{\theta,\mathrm{loc}}-z+E_b&N_b\\
M_b&D_b-z
\end{pmatrix}.
\tag{9}
$$

On dyadic annuli, the companion gives $\|E_b\|+\|M_b\|+\|N_b\|\le CR^{-\beta_\theta}$ for some fixed $\beta_\theta>0$, in the indicated retained and complementary form norms. The complex estimate is proved for bounded holomorphic form coefficients; the complementary inverse follows from direct complex coercivity.

These bounds extend to the whole exterior cone (7):

$$
\|E_b\|_{\mathcal V_{b,\mathrm{loc}}\to\mathcal V_{b,\mathrm{loc}}^*}
+\|M_b\|_{\mathcal V_{b,\mathrm{loc}}\to\mathcal E_b^*}
+\|N_b\|_{\mathcal E_b\to\mathcal V_{b,\mathrm{loc}}^*}
\le C R^{-\beta_\theta}.
\tag{10}
$$

To see this, choose a smooth dyadic partition in $r$, with squared sum one and derivatives $O(r^{-1})$. It commutes with $J_b$ and $P_b$. The sums of the localized child, center, and complementary reference norms are bounded by their global norms plus $C\|r^{-1}u\|^2$. The exact sesquilinear IMS remainder for the actual complex form has bounded metric coefficient and is $O(R^{-2})$ in these norms. Cauchy–Schwarz in the annular sum proves (10); the same argument applies to each mixed pairing. No child cutoff is exhausted.

The exact binary Schur remainder on the cone is therefore

$$
V_b(z)=E_b-N_bR_{Q,b}(z)M_b,\qquad
\|V_b(z)\|_{\mathcal V_{b,\mathrm{loc}}\to\mathcal V_{b,\mathrm{loc}}^*}
\le C R^{-\beta_\theta}.
\tag{11}
$$

Equation (11) alone does not invert a Dirichlet child cone. That issue is resolved below by extension to the full model (5).

## Regular breakup block

In a regular normal tube use the labeled Cartan coordinate $c\in\mathbb R^{18}$, its Weyl identification, and $Y$ normal to the commuting stratum. The cone has

$$
\min_\alpha|d_\alpha(c)|\ge\epsilon_{\rm reg}\rho,\qquad
\rho=|c|>R,\qquad |Y|<K.
\tag{12}
$$

Retain all three root oscillators and the full Cartan Clifford module. Their fast ground line has a normalized real even-cutoff section $j_c$. On the labeled cover, each root fermion line has its Spin(9)-equivariant section and zero Berry connection, as at rank two. Real Gaussian normalization preserves this property. The product consequently satisfies

$$
j_c^*D_cj_c=0.
\tag{13}
$$

Residual torus charge is zero rootwise. Root permutations and reversals give the fixed finite Weyl action on the vacuum times the complete Cartan Clifford module. Thus the leading slow form is the ordinary Cartan kinetic form $K_{\rm C}$ with this Weyl rule.

Gaussian differentiation gives

$$
\begin{aligned}
\||Y|^mD_c^kj_c\|_f&\le C\rho^{-m/2-k},\\
\||Y|^mD_Yj_c\|_f&\le C\rho^{(1-m)/2},\\
\|H_f(c)j_c\|_f+\|j_c-v_c\|_f&\le Ce^{-c_\epsilon\rho}.
\end{aligned}
\tag{14}
$$

The actual regular and blended coefficients from the global construction have fast metric error $O_\epsilon(|Y|/\rho)$, first-order density/gauge coefficients $O_\epsilon(\rho^{-1})$, potential remainder $O_\epsilon(\rho|Y|^3+|Y|^4)$, and transverse fermion multiplier $O(|Y|)$. Their exact leading form is $aK_{\rm C}+e^{i\theta}q_f$.

The normalized embedding $J_rf=j_cf$ has no radial taper. Equations (13)–(14) give bounded maps between the slow $H^1_0$ space and the actual local form domain in both directions, so $P_r=J_rJ_r^*$ and $Q_r$ preserve that domain and its temporary Dirichlet boundaries. The root gap and a fast IMS cutoff equal to one on $\operatorname{supp}j_c$ give

$$
q_f[\eta_b w]\ge c_\epsilon\|\rho^{1/2}\eta_bw\|^2,
\qquad Q_rw=w.
\tag{15}
$$

On this complement the separate fast kinetic and quadratic potential are controlled by $q_f$. The displayed errors are absorbable in the rotated real part of $aK_{\rm C}+e^{i\theta}q_f$ after increasing $R$. The fast collar is bosonically coercive. This proves a uniform actual inverse $R_{Q,r}(z):\mathcal E_r^*\to\mathcal E_r$ for bounded $z$.

For the retained and mixed terms define

$$
\begin{aligned}
\zeta(f)^2&=\|\rho^{-3/4}\nabla_cf\|^2+\|\rho^{-1/4}f\|^2,\\
\eta(f)^2&=\|\rho^{-3/2}\nabla_cf\|^2+\|\rho^{-1}f\|^2.
\end{aligned}
$$

The exact coefficient and Gaussian bounds imply

$$
\begin{aligned}
|q_{i\theta}[J_rg,J_rf]-aK_{\rm C}[g,f]|
&\le C\zeta(g)\zeta(f),\\
|q_{i\theta}[w,J_rf]|+|q_{i\theta}[J_rf,w]|
&\le C\|w\|_{\mathcal E_r}\eta(f).
\end{aligned}
\tag{16}
$$

For example, the fast metric expectation is bounded by

$$
\|D_Yj_c\|_f\,
\|(|Y|/\rho)D_Yj_c\|_f
=O(\rho^{1/2})O(\rho^{-1})
=O(\rho^{-1/2}).
$$

Absolute cubic and transverse fermion expectations have the same order; no odd-term cancellation is needed. The slow principal, first-order, and scalar coefficient bounds are respectively $\rho^{-3/2}$, $\rho^{-1}$, and $\rho^{-1/2}$, giving the weights in $\zeta$. For the mixed bound, $J_r^*w=0$ gives $j_c^*D_cw=-(D_cj_c)^*w$. The remaining cubic and fermion outputs have norm $O(\rho^{-1/2})$ and gain another $\rho^{-1/2}$ against the complementary gap. Fast derivative terms use $\|(|Y|/\rho)D_Yj_c\|=O(\rho^{-1})$.

Exact elimination therefore leaves $aK_{\rm C}-z$ plus an $H^1\to H^{-1}$ error of norm $O(R^{-1/2})$. The Dirichlet Cartan Laplacian on any of the chosen slow regular cones is self-adjoint and nonnegative. Its form inverse off $a[0,\infty)$ is bounded by

$$
\sup_{\lambda\ge0}\frac{1+\lambda}{|a\lambda-z|},
\tag{17}
$$

independently of the radius and the slow boundary. A Neumann series gives the actual local regular inverse for sufficiently large $R$. All angular modes remain in the same $H^1$ space.

## Collar of the actual map

The binary estimates apply where the global map is exactly nested. The regular estimates must also cover an open collar of that region at a regular commuting configuration; a transition cannot be left untreated.

Use the analytic gauge alignment of the global construction on such a collar, including where the nested map has not yet been aligned in the global blending prescription. Its parameter satisfies

$$
|\Omega_s|\le C|s||Y|/\rho,\qquad
|D\Omega_s|\le C|s|/\rho,\qquad
|D^2\Omega_s|\le C|s|/\rho^2.
\tag{18}
$$

For real $s$, write the aligned map as $\widetilde\Psi_s(X)=\operatorname{Ad}_{g_s(X)}\Psi_s(X)$, with $g_s=\exp(i\Omega_s)$. The alignment acts on the image coordinate by $F_s(Z)=\operatorname{Ad}_{g_s(\Psi_s^{-1}Z)}Z$, so $\widetilde\Psi_s=F_s\circ\Psi_s$. It is $F_s$ that is equivariant and orbit preserving. On a principal orbit chart it fixes the quotient coordinate and acts by right translation on the compact gauge-orbit Haar coordinate, hence preserves the ambient disintegration measure and has Jacobian one. Thus the two deformation Jacobians agree, and their physical pullbacks differ by the finite fermion multiplier

$$
W_s(X)=\mathcal R_{\rm F}(\exp(i\Omega_s(X))).
$$

The statement extends across the chart by smoothness. On real $s$, $W_s$ is unitary; its inverse and the corresponding coefficient identity continue holomorphically to the small parameter disk. The aligned physical operator is $W_sH_sW_s^{-1}$ locally, with the representation convention fixed by the physical pullback.

Conjugating back does not change the scalar principal coefficients. It adds first-order matrix coefficients $O(\rho^{-1})$, scalar coefficients $O(\rho^{-2})$, and a change of the leading linear fermion matrix bounded by $C\rho|\Omega_s|=O(|Y|)$. The bosonic potential commutes with $W_s$. These are precisely within the regular bounds used in (14)–(16). Thus those estimates hold for the actual unaligned nested map on a regular low-normal-width collar as well.

This local change of physical trivialization does not alter the global coordinate deformation. It supplies overlapping supports for the exact binary region and the actual regular region. Where the child in that collar is a fixed positive distance from its own commuting locus, the global potential argument instead places the point in the coercive region.

The resulting finite physical cover outside a large ball has binary pieces, regular pieces, and pieces on which $V\ge c\rho^2$. It admits a smooth invariant squared partition. Its noncompact slow-ratio derivatives are $O(\rho^{-1})$, while derivatives of fixed fast-width cutoffs are bounded and supported in the coercive region. Compact radial transitions are allowed separately.

## Small noncompact commutator

The following estimate uses the actual global real form and avoids bounding its unweighted bosonic kinetic energy. Let

$$
m(X)=\frac12\langle X\rangle^{-1/2},
\qquad n=(1-m^2)^{1/2},
\qquad m^2+n^2=1.
$$

The real physical IMS identity and $q_3\ge0$ give

$$
q_3[mu]\le q_3[u]+C\|u\|^2.
$$

Since $V\ge0$ and $V_F\ge-C|X|$, while $|X|m^2\le C$, this implies

$$
\boxed{
\|\langle X\rangle^{-1/2}\nabla u\|
\le C\|u\|_{\mathcal Q_3}.
}
\tag{19}
$$

The estimate starts on the physical compact core and passes to its completion. It includes all child and fast cancellation.

For a real invariant scalar cutoff $\chi$, the exact complex form commutator is

$$
\begin{aligned}
c_\chi[v,u]
&:=q_{i\theta}[v,\chi u]-q_{i\theta}[\chi v,u]\\
&=\frac12\int
\left[
(\nabla\bar v)^TA_\theta(d\chi)u
-\bar v(d\chi)^TA_\theta\nabla u
\right]\,dX.
\end{aligned}
\tag{20}
$$

Potential terms and the half-density first-order terms cancel. The ambient metric $A_\theta$ is uniformly bounded. For slow-ratio derivatives $|d\chi|\le C/\rho$ supported in $\rho>R$, (19) gives

$$
\|[H_{3,\theta},\chi]\|_{\mathcal Q_3\to\mathcal Q_3^*}
\le C R^{-1/2}.
\tag{21}
$$

For a fixed-width derivative supported where $V\ge c\rho^2$, localize once more inside a slightly larger coercive region. Its actual form controls the separate kinetic and potential energies, so

$$
\|\nabla u\|_{\operatorname{supp}d\chi}
\le C\|u\|_{\mathcal Q_3},\qquad
\|u\|_{\operatorname{supp}d\chi}
\le CR^{-1}\|u\|_{\mathcal Q_3}.
$$

Equation (20) is then $O(R^{-1})$ as a form map. Finally, if $d\chi$ has bounded full-configuration support, (20) is compact $\mathcal Q_3\to\mathcal Q_3^*$ by local $H^1$ control and Rellich. Thus the noncompact transition errors are small, while compactness is used only at the bounded interface.

## Binary local parametrix

Fix $z\notin\Sigma_\theta$. In the local binary cone let $K_b$ denote the restriction of the full model form (5), and use (9)–(11). Choose a smooth slow cutoff $\alpha$, supported strictly inside the larger cone and equal to one on the slow projection of the support of the eventual physical partition function $\chi_b$. It also vanishes near the temporary inner boundary. Its derivatives are $O(r^{-1})$ outside that compact boundary region.

Multiplication by $\alpha$ maps the full model form space $\mathcal V_b$ boundedly into the local Dirichlet coefficient space, with a constant independent of the exterior radius. This follows from the child charge product rule and the center kinetic form. Extend the actual Schur error by

$$
W_b(z)[g,f]=V_b(z)[\alpha g,\alpha f].
\tag{22}
$$

Equation (11) makes its full-space $\mathcal V_b\to\mathcal V_b^*$ norm tend to zero. Equations (6) and (22) therefore invert

$$
A_\theta-z+W_b(z)
\tag{23}
$$

on the full tensor-model form space for large $R$.

Here is the exact local source algebra. Split a localized physical source as $(h_P,h_Q)$, and extend the retained source to the full model by $\widetilde h_P(f)=h_P(\alpha f)$. Put

$$
\begin{aligned}
f&=(A_\theta-z+W_b(z))^{-1}
\left(\widetilde h_P-\alpha N_bR_{Q,b}(z)h_Q\right),\\
f_{\rm loc}&=\alpha f,\\
w&=R_{Q,b}(z)\bigl(h_Q-M_bf_{\rm loc}\bigr),\\
u_b&=J_bf_{\rm loc}+w.
\end{aligned}
\tag{24}
$$

Every line is a bounded map between the stated form spaces. The complementary equation is exact. The difference between the retained equation and $h_P$ consists of

$$
[K_b,\alpha]f
+(1-\alpha^2)\bigl(V_b(z)\alpha f+N_bR_{Q,b}(z)h_Q\bigr),
\tag{25}
$$

where the source itself agrees with $h_P$ on the region $\alpha=1$. Both terms vanish when tested on the slow projection of $\operatorname{supp}\chi_b$: the first has support where $d\alpha\ne0$, and the second has its displayed output multiplier. This remains true although $V_b(z)$ is nonlocal. No commutation of $V_b(z)$ with a cutoff is assumed.

Consequently the local weak equation is exact on $\operatorname{supp}\chi_b$. Extending $\chi_bu_b$ to the global physical space produces only the commutator $[H_{3,\theta},\chi_b]u_b$. The scalar physical cutoff need not commute with $P_b$; its slow support lying where $\alpha=1$ is sufficient for the preceding tested identity.

This construction uses the full tensor inverse and retains the actual cone boundary through cutoff extension. It never infers a Dirichlet cone inverse from (6).

## Global Fredholm parametrix

Choose the finite squared partition described above, adding one compact interior piece. Binary pieces use (24). Regular pieces use their actual local form inverse from (17). Coercive pieces use their direct complex Lax–Milgram inverse: on their exterior support $\operatorname{Re}q_{i\theta}\ge c(T+V)-C$, with $V\ge c\rho^2$. The interior piece uses a Dirichlet form inverse at a sufficiently negative parameter.

Apply each local construction to $\chi_j h$, multiply its output by $\chi_j$, extend by zero, and sum. This defines a bounded map

$$
G_\theta(z):\mathcal Q_3^*\longrightarrow\mathcal Q_3.
$$

The local retained and complementary norm bounds are uniform in the exterior radius. The binary identity (25), the exact regular and coercive inverses, and $\sum_j\chi_j^2=1$ give

$$
T_\theta(z)G_\theta(z)
=I_{\mathcal Q_3^*}+S_R(z)+C_R(z),
\qquad
\|S_R(z)\|\longrightarrow0,
\qquad C_R(z)\text{ compact}.
\tag{26}
$$

The small terms are exactly the noncompact commutators in (21) and their coercive analogues. The compact terms come from the bounded interface and the difference between the chosen interior inverse parameter and $z$. On a bounded interior domain the form embedding into $L^2$ is compact, which proves compactness of that parameter-change term without an operator-domain regularity assumption.

Increase $R$ until $\|S_R(z)\|<1/2$. Then (26) is a right regularizer modulo compact operators. Repeat the construction for $-\theta,\bar z$ and take the form adjoint to obtain a left regularizer. The actual form-adjoint identity is $T_\theta(z)^*=T_{-\theta}(\bar z)$, and $\Sigma_{-\theta}=\overline{\Sigma_\theta}$. This proves Fredholmness off $\Sigma_\theta$, by (4), on the original global physical domain.

The index is zero. Indeed $\Sigma_\theta+a[0,\infty)=\Sigma_\theta$, so a point outside it remains outside under translation by $-ta$, $t\ge0$. The child spectral wedge places $\Sigma_\theta$ in $\operatorname{Re}(\bar a z)\ge0$ for the fixed small angle. Every point of its complement can therefore be connected to the opposite open half-plane by such a translation and then to a sufficiently negative real resolvent point. The complement is connected, and the Fredholm index is constant there.

## Essential lower inclusion

Fix $\mu\in\sigma(H_{2,\theta})$ and $\lambda\ge0$, and put $z=\mu+a\lambda$. The binary model theorem supplies normalized child approximate eigenvectors with bounded child form norm: off the child ray use an eigenvector; on the ray use the actual SU(2) singular sequence. Boundedness of their form norm also follows from the child coercivity estimate and their bounded operator graph norm.

Approximate them in the child form norm by smooth compact physical core vectors $u_n$. Since $H_{2,\theta}-\mu$ is bounded from $\mathcal Q_2$ to $\mathcal Q_2^*$, the approximants can be chosen so that

$$
\|u_n\|\to1,\qquad
\sup_n\|u_n\|_{\mathcal Q_2}<\infty,\qquad
\|(H_{2,\theta}-\mu)u_n\|_{\mathcal Q_2^*}\to0.
\tag{27}
$$

Let $b_n$ bound their child supports. Choose normalized smooth free center packets $f_n$ of energy $\lambda$, with bounded $H^1$ norm and free residual tending to zero. Translate them to radius $R_n\to\infty$, with packet width $L_n\to\infty$ such that

$$
\frac{b_n+L_n}{R_n}\longrightarrow0.
\tag{28}
$$

The slow products $F_n=u_n\otimes f_n$ have bounded full model form norm, unit norm asymptotically, and

$$
\|(A_\theta-z)F_n\|_{\mathcal V_b^*}\to0.
\tag{29}
$$

They lie deep inside an actual nested binary region. Embed them with the normalized covariant section and set $\Psi_n=J_bF_n$. These are actual physical form vectors with norm tending to one, uniformly bounded $\mathcal Q_3$ norm, and supports escaping every bounded configuration set.

For a global physical test vector, localize to a binary annulus containing $\Psi_n$, with cutoff equal to one near its support. Such localization is uniformly bounded on $\mathcal Q_3$. Split the localized test into its retained and complementary parts. Equations (10), (27), and (29) give

$$
\|T_\theta(z)\Psi_n\|_{\mathcal Q_3^*}
\le C\left(
\|(A_\theta-z)F_n\|_{\mathcal V_b^*}
+R_n^{-\beta_\theta}\|F_n\|_{\mathcal V_b}
\right)\longrightarrow0.
\tag{30}
$$

No complementary reconstruction is required because both actual mixed form maps already tend to zero. Since the compact physical core is dense and the forms are local, escaping support and the bounded form norm make $\Psi_n$ weakly null in $\mathcal Q_3$. After normalization, (30) excludes form Fredholmness and hence operator Fredholmness by (4).

This proves $\Sigma_\theta\subset\sigma_{\mathrm{ess,F}}(H_{3,\theta})$. In particular, taking a child ray point at zero supplies the breakup ray without assuming a normalizable child zero mode. Together with (26), it proves (2). The argument uses form-core approximation only; it does not assume that a compact cutoff approximates an arbitrary complex child eigenvector in the operator graph norm.

## Positive real pole

The binary model theorem proves that the child spectrum lies in the closed wedge between the physical and rotated rays. Both imaginary parts in $\mu+a\lambda$ have the same sign, so a positive real sum requires $\lambda=0$ and a positive real child pole. The SU(2) real-pole theorem identifies these exactly with $\mathcal T_2$. This proves (3); nonreal child poles still generate the nonreal essential rays in (1).

Fix $E>0$ with $E\notin\mathcal T_2$. The global SU(3) form has the initial physical resolvent identity and total complex forward Gaussian families, by the dimension-independent proof cited in the global construction. Applying the real-axis residue argument of [real SU(2) distorted pole](su2-real-distorted-pole.md) now gives

$$
\boxed{
E\in\sigma_{\mathrm p}(H_3)
\quad\Longleftrightarrow\quad
E\text{ is a pole of }(H_{3,\theta}-z)^{-1},
\qquad E\notin\mathcal T_2.
}
\tag{31}
$$

These poles have order one, and their Riesz rank equals the finite physical eigenspace dimension. The proof uses the physical resolvent bound $|\operatorname{Im}z|^{-1}$ to eliminate higher tested Laurent coefficients, totality at both parameter signs to eliminate the operator coefficients, and the vertical spectral-measure limit to identify the residue.

On the semisimple nonzero pole space, the actual [holomorphic physical supercharges](holomorphic-physical-supercharge.md), divided by $\sqrt E$, generate the complex Clifford algebra on sixteen generators. Hence the common multiplicity in (31) is a positive multiple of $256$.

The positive physical point spectrum of $H_3$ is therefore locally finite on every compact interval disjoint from $\mathcal T_2$. At $E\in\mathcal T_2$, the deformed operator is essential by (3), and the finite-pole argument makes no claim. Neither the child threshold set nor the positive SU(3) point spectrum has been proved empty. Zero remains on the essential ray.
