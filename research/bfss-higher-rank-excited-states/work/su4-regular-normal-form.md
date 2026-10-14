# SU(4) regular normal form

Date: 2026-10-14. Batch: 043. Status: an actual local common form and fixed-vacuum Schur reduction on the regular SU(4) commuting stratum. The six external root planes are retained explicitly. The [entry](../ENTRY.md) was read in full during this batch. The new derivation awaits independent review. Global compatibility of deformation maps remains separate.

## Result

On the labeled Cartan cover write

$$
C_i=\operatorname{diag}(c_{1i},c_{2i},c_{3i},c_{4i}),
\qquad \sum_{a=1}^4c_a=0,
\qquad r=|C|.
\tag{1}
$$

Fix a compact normalized regular shape set with

$$
\min_{a<b}|d_{ab}|\ge gr,
\qquad d_{ab}=c_a-c_b,
\tag{2}
$$

where $g>0$ is fixed. Enlarge that shape set slightly before choosing coordinates. In its true normal tube, use

$$
X=C+Y,
\qquad
\sum_i d_{ab,i}Y_i^{ab}=0\quad(a<b),
\qquad
r>R_0,\quad |Y|<K,
\tag{3}
$$

with fixed $K$. The six positive roots each have sixteen real transverse coordinates, so the fast dimension is $96$. The Cartan center dimension is $27$. Gauge reconstruction and the Weyl identification are understood.

The actual local coordinate map is

$$
\Psi_s(C,Y)=(e^sC,e^{-s/2}Y).
\tag{4}
$$

Its exact physical pullback, including the full density, defines a holomorphic common closed sectorial form satisfying

$$
\boxed{|q_s[u]-q_0[u]|
\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr).}
\tag{5}
$$

Retain the fixed real normalized product vacuum, with an invariant even fast cutoff and fiberwise normalization. Its projection preserves this actual common form domain. On a compatible slow annulus $r\asymp R$, the complementary form has a uniform energy-dual inverse and Hilbert-space inverse $O(R^{-1})$ for bounded $z$ and fixed sufficiently small complex $s$.

The exact retained Schur form is

$$
\boxed{
S_s(z)=e^{-2s}T_C-z+V_{R,s}(z),
\qquad
\|V_{R,s}(z)\|_{\mathcal V_C\to\mathcal V_C^*}
\le C R^{-1/2}.
}
\tag{6}
$$

Here $T_C$ is the ordinary Cartan kinetic form, with its trace metric, complete Cartan Clifford module, and the physical Weyl rule; $\mathcal V_C$ is its local Dirichlet $H^1$ form space with norm $T_C+1$. The rate in (6) holds directly for complex $s$ in a fixed small disk. No loss from a two-constants argument is needed on this child-free normal chart.

## Exact normal coordinate

The regular commuting manifold is smooth on (2). Its tangent space is the orthogonal sum of Cartan variations and the gauge-orbit directions $([u,C_i])_i$. The orthogonal normal condition is precisely (3). The normalized compact shape set has a uniform tubular neighborhood, whose homogeneous extension supplies the intrinsic nearest commuting tuple and its normal coordinate. This is the regular case of the explicit flag construction in [SU(4) cluster cover](su4-cluster-cover.md#intrinsic-coordinate-and-external-curvature).

For real $s$, (4) preserves the normal condition and the center shape; its tube is mapped diffeomorphically to its image for small $s$. It is equivariant under gauge, Spin(9), permutations, and canonical conjugation. Complex continuation is performed in the fixed real source coordinate. A spatial cutoff is not evaluated at a complex argument.

Use local orthonormal frames of the six root-normal bundles. Their connection has size $O_g(r^{-1})$ and is homogeneous of degree minus one in the center. Let $D_C$ be the corresponding horizontal center derivative. It includes the entire normal orbital connection, without an angular cutoff. Scalar normal dilation commutes with that connection. Define

$$
t_C[u]=\tfrac12\|D_Cu\|^2,
\qquad t_Y[u]=\tfrac12\|D_Yu\|^2.
\tag{7}
$$

The center mass metric is included in these expressions. Finite frame changes define the same intrinsic forms.

For clarity, the actual Gauss contribution can be read from the orbit--slice differential. Its slow, transverse, and longitudinal rows have the block form

$$
\begin{pmatrix}
I&0&B_Y\\
C_t&I&D_Y^{\rm orb}\\
C_\ell&0&K_C+K_Y
\end{pmatrix},
\tag{8}
$$

where $K_C$ is the longitudinal orbit map, $\|K_C^{-1}\|\le C_g/r$, the three coefficients $B_Y,D_Y^{\rm orb},K_Y$ are $O_g(|Y|)$, and $C_t,C_\ell=O_g(|Y|/r)$. The tangential part $C_t$ is included in $D_C$. In contrast to a two-block symmetric pair, $D_Y^{\rm orb}$ and $K_Y$ need not vanish: commutators of off-block root directions can have an off-block component.

With the exact finite fermion Gauss multiplier $S$, the remaining longitudinal covector is

$$
\xi_\ell
=\bigl(K_C+K_Y-C_\ell B_Y\bigr)^{-*}
\bigl(S-B_Y^*p_{\rm h}-(D_Y^{\rm orb})^*p_Y\bigr),
\qquad
\xi_C=p_{\rm h}-C_\ell^*\xi_\ell,
\quad\xi_Y=p_Y.
\tag{9}
$$

The physical kinetic form is the sum of these actual positive squares before density flattening. All eliminated gauge momenta are the finite full SU(4) fermion representation; no child or spectator color generator is being discarded in this regular chart.

The exact density is the positive determinant of the longitudinal matrix in (9), up to its fixed orbit factor. Its leading factor is $\prod_{a<b}|d_{ab}|^2$, and its relative correction is $O_g(|Y|/r)$. Logarithmic first derivatives have size $O_g(r^{-1})$ and second derivatives $O_g(r^{-2})$ on a fixed-width tube. Consequently exact density flattening, (8)--(9), and a fixed finite frame cover give the following convenient coefficient bounds relative to $t_C+t_Y$:

$$
\begin{array}{c|c}
\text{principal metric correction}&C_g|Y|/r\\
\text{first-order density or gauge coefficient}&C_g/r\\
\text{scalar density or gauge coefficient}&C_g/r^2.
\end{array}
\tag{10}
$$

Some principal and spin terms in (9) are smaller, of order $|Y|^2/r^2$ or $|Y|/r^2$; the weaker bounds (10) suffice. All coefficients in (10) have holomorphic continuations under (4), uniform on a fixed small parameter disk. Their anchored parameter differences gain a factor $|s|$. This follows directly from the inverse series for the matrix in (9), whose leading part is boundedly invertible after division by $r$.

## Six-root fast form

Put

$$
(L_CY)_{ij}=[C_i,Y_j]+[Y_i,C_j].
\tag{11}
$$

The complete frozen fast form is

$$
H_f(C)=\tfrac12p_Y^2+\tfrac12\|L_CY\|^2+V_{F,f}(C)
=\frac1{16}\sum_{\alpha=1}^{16}E_\alpha(C)^2\ge0.
\tag{12}
$$

The equality is the spinor-traced frozen charge identity. The external maps $K_i=\operatorname{ad}(C_i)|_{\mathfrak n}$ satisfy $[K_i,K_j]=0$, and their six root factors decouple. On each root the bosonic zero-point energy $8\omega_{ab}$ cancels the finite-fermion ground energy $-8\omega_{ab}$, where $\omega_{ab}$ is the root frequency and is uniformly comparable to $|d_{ab}|$. Let $q_f$ denote the nonnegative form in (12), and let $v_C$ be its normalized product vacuum. The complete Cartan Clifford module is a spectator.

There are constants depending only on (2) such that

$$
H_f(C)\ge c_g r(1-P_f(C)),
\qquad
t_Y+V_2\le C_g(q_f+r\|\cdot\|^2),
\qquad
P_f=|v_C\rangle\langle v_C|,
\tag{13}
$$

where $V_2=\tfrac12\|L_CY\|^2$. The first inequality holds on the full fast oscillator and Clifford space; the physical torus neutrality only improves its numerical occupation gap.

The actual polynomial potential is

$$
V(C+Y)=V_2(C,Y)
 +\langle L_CY,[Y,Y]\rangle
 +\tfrac12\|[Y,Y]\|^2,
\tag{14}
$$

and its Yukawa multiplier is $V_{F,f}(C)+V_F(Y)$. In particular the three-root interactions in $[\mathfrak n,\mathfrak n]_{\mathfrak n}$ produce an actual cubic term, bounded by $C_gr|Y|^3$. It is retained; no symmetric-pair cancellation is assumed. The remaining quartic and transverse fermion terms are bounded by $C|Y|^4$ and $C|Y|$.

Under (4), the fast kinetic, quadratic potential, and leading fermion multiplier all have factor $e^s$. The horizontal center kinetic form has factor $e^{-2s}$. The cubic, quartic, and transverse fermion factors are respectively $e^{-s/2}$, $e^{-2s}$, and $e^{-s/2}$. Therefore the exact pulled-back form has

$$
q_s=e^{-2s}t_C+e^s q_f+\mathcal E_s,
\tag{15}
$$

where the geometric part of $\mathcal E_s$ has (10), and its multiplication part has the bounds following (14), uniformly also for small complex $s$.

## Common physical form

Use the nonnegative reference

$$
q_{\rm ref}=t_C+q_f.
\tag{16}
$$

On $|Y|<K$, multiply the second inequality in (13) by $r^{-1}$. It controls the decaying fast metric terms in (10). Also

$$
r|Y|^3\le C_Kr^{-1}V_2(C,Y),
\tag{17}
$$

and the quartic and transverse fermion multipliers are bounded on the fixed tube. First-order terms are bounded by a decaying kinetic form plus a bounded scalar form. Thus, on the actual compact physical core,

$$
|q_0-q_{\rm ref}|
\le C_{g,K}R_0^{-1}q_{\rm ref}+C_{g,K}\|\cdot\|^2.
\tag{18}
$$

The same calculation with anchored coefficient differences gives

$$
\begin{aligned}
q_s-q_0
&=(e^{-2s}-1)t_C+(e^s-1)q_f+\mathcal E_s-\mathcal E_0,\\
|\mathcal E_s-\mathcal E_0|
&\le C_{g,K}|s|\bigl(R_0^{-1}q_{\rm ref}+\|\cdot\|^2\bigr).
\end{aligned}
\tag{19}
$$

For large fixed $R_0$, (18) identifies the closure of the physical core in $q_{\rm ref}+\|\cdot\|^2$ with the shifted actual Dirichlet form domain. Equation (19) proves (5). Polarization, the small relative bound, and core coefficient holomorphy give the common closed sectorial continuation. This procedure groups the fast kinetic, quadratic, and fermion terms before closure; it does not require their separate unweighted expectations to remain finite on a retained slow state.

Each individual actual transformed supercharge has a uniform bound on this same domain, which does not follow merely from common-form holomorphy. The exact charge chain rule in (8)--(9) gives on the compact core

$$
Q_\alpha(s)=e^{-s}Q_{C,\alpha}+e^{s/2}E_\alpha(C)
+\mathcal R_{\alpha,s},
\qquad
\sup_{|s|<s_0}\|Q_\alpha(s)u\|
\le C\bigl(q_{\rm ref}[u]+\|u\|^2\bigr)^{1/2}.
$$

To prove the bound, the center term is controlled by $t_C$, and the averaged-square identity (12) bounds each $E_\alpha$ by $4q_f^{1/2}$. The derivative terms in $\mathcal R_{\alpha,s}$ have coefficients $O_g(|Y|/r)$ multiplying horizontal center or fast derivatives; its remaining density and gauge multipliers are $O_g(r^{-1})$, and its extra commutator potential is $O(|Y|^2)$. The fixed width bounds the latter. For the fast derivative remainder, (13) controls the squared norm through $r^{-2}(t_Y+V_2)\le C_g(r^{-2}q_f+r^{-1}\|\cdot\|^2)$. The center derivative remainder is controlled directly by $t_C$. These estimates hold coefficientwise for complex $s$ in the fixed disk. They extend each $Q_\alpha(s)$ to a bounded holomorphic map from $\mathcal V$ to the physical Hilbert space, uniformly in $\alpha$, without asserting $q_s=16^{-1}\sum_\alpha\|Q_\alpha(s)\cdot\|^2$ at nonreal $s$.

## Fixed vacuum and domain

The usual parallel root section and the real normalized Gaussian give the product vacuum $v_C$. Rootwise Berry connection vanishes. The six-factor product therefore has zero Berry connection as well. Choose an invariant real even cutoff $\beta(Y)$, equal to one on $|Y|<K/3$ and zero on $|Y|>2K/3$, and set

$$
j_C=\frac{\beta v_C}{\|\beta v_C\|_f},
\qquad
Jf=j_Cf,
\qquad
P=JJ^*,\quad Q=1-P.
\tag{20}
$$

The cutoff and normalization preserve the zero Berry form: the Gaussian and cutoff are real, while the fermion factor is independent of $Y$ and has zero Berry coefficient. Thus

$$
\langle j_C,D_Cj_C\rangle_f=0.
\tag{21}
$$

The section is neutral under the Cartan torus. On the labeled cover, root permutations and reversals give the fixed Weyl rule inherited from the actual fast line and the complete Cartan Clifford module. The parallel section makes that action constant on the coefficient fiber. No extra angular projection is imposed. Consequently the leading retained kinetic form is the ordinary flat $T_C$ with this physical Weyl rule.

The explicit root Gaussians and (2) imply, for each prescribed finite $m,k$,

$$
\begin{aligned}
\||Y|^mD_C^kj_C\|_f&\le C_{m,k}r^{-m/2-k},\\
\||Y|^mD_Yj_C\|_f&\le C_m r^{(1-m)/2},\\
\|H_f(C)j_C\|_f+\|j_C-v_C\|_f&\le Ce^{-cr}.
\end{aligned}
\tag{22}
$$

The last bound absorbs harmless polynomial factors into a smaller positive $c$. All required differentiated tail bounds hold as well.

The bounded fiber derivative $[D_C,P]=O(r^{-1})$ gives

$$
t_C[Pu]\le2t_C[u]+CR_0^{-2}\|u\|^2,
\qquad
q_f[Pu]\le Ce^{-cR_0}\|u\|^2.
\tag{23}
$$

Hence $P,Q$ preserve the reference and actual common form domain uniformly. The product rule and (22) also give bounded maps $J:\mathcal V_C\to\mathcal V$ and $J^*:\mathcal V\to\mathcal V_C$. Their slow supports agree, and $j_C$ vanishes near the fast boundary. They therefore preserve the compatible slow Dirichlet trace and the physical gauge and permutation conditions. The construction does not require a fast projection to preserve a sharp boundary in total ambient radius.

## Actual complementary inverse

Extend a Dirichlet fast vector by zero to the full fast plane. The cut projection in (20) differs from $P_f$ by $O(e^{-cr})$. The first inequality in (13) therefore gives

$$
q_f[w]\ge c_g\|r^{1/2}w\|^2,
\qquad w\in\mathcal V_Q:=Q\mathcal V,
\tag{24}
$$

for large $R_0$. In particular the separate fast kinetic and quadratic potential are controlled by $q_{\rm ref}$ on this complement. Use (18), followed by (5), to obtain directly for small fixed $|s|$ and bounded $z$

$$
\operatorname{Re}\bigl(q_s[w]-z\|w\|^2\bigr)
\ge c\,q_{\rm ref}[w],
\qquad
q_{\rm ref}[w]\ge c_g\|r^{1/2}w\|^2,
\tag{25}
$$

after increasing $R_0$. Define $D_s$ by restriction of the actual sectorial form to $\mathcal V_Q$. Its inverse is a bounded map from the complementary energy dual to the energy space. If $A_Q$ represents $q_{\rm ref}|_{\mathcal V_Q}$, then

$$
\|A_Q^{1/2}(D_s-z)^{-1}A_Q^{1/2}\|\le C,
\qquad
\|(D_s-z)^{-1}\|\le C/R_0,
\tag{26}
$$

with the first expression interpreted through the form inverse. On $r\asymp R$ the second estimate is $C/R$. This is coercivity of the actual complex compression, rather than analytic continuation of an undeformed oscillator gap.

## Retained and mixed form

On a compatible slow annulus $r\asymp R$, define

$$
\begin{aligned}
\zeta(f)^2&=\|r^{-3/4}\nabla_Cf\|^2+\|r^{-1/4}f\|^2,\\
\eta(f)^2&=\|r^{-3/2}\nabla_Cf\|^2+\|r^{-1}f\|^2.
\end{aligned}
\tag{27}
$$

Use $\|w\|_{\mathcal E}^2=q_{\rm ref}[w]$ on $\mathcal V_Q$. The coefficient bounds (10), (14), and the Gaussian bounds (22) give

$$
\begin{aligned}
|q_s[Jg,Jf]-e^{-2s}T_C[g,f]|
&\le C\zeta(g)\zeta(f),\\
|q_s[w,Jf]|+|q_s[Jf,w]|
&\le C\|w\|_{\mathcal E}\eta(f).
\end{aligned}
\tag{28}
$$

These are first real-form estimates and, by the same coefficient calculation, hold uniformly for complex $s$ in the chosen disk. At a complex parameter the two mixed forms are estimated separately, not identified as adjoints.

Here are the relevant powers. A fast metric correction has retained size bounded by

$$
\|D_Yj_C\|_f\,
\|(|Y|/r)D_Yj_C\|_f
\le C r^{1/2}r^{-1}=Cr^{-1/2}.
\tag{29}
$$

The retained slow principal, mixed first-order, and scalar coefficients are bounded respectively by $r^{-3/2}$, $r^{-1}$, and $r^{-1/2}$, yielding the first line of (28). The cubic and transverse fermion expectations are also $O(r^{-1/2})$; no odd-term cancellation is needed. The Born--Huang term from (21) is smaller, $O(r^{-2})$.

For a complementary vector, (24) controls $D_Yw$, $D_Cw$, and $r^{1/2}w$ by its energy norm. Thus the fast principal error uses $\|(|Y|/r)D_Yj_C\|_f=O(r^{-1})$. Slow derivative errors acting on $Jf$ have size $O(r^{-3/2})\nabla_Cf$. The cubic and transverse fermion outputs have norm $O(r^{-1/2})\|f\|$ and gain a further factor $r^{-1/2}$ against $w$.

For the leading horizontal kinetic term, differentiating $J^*w=0$ gives

$$
j_C^*D_Cw=-(D_Cj_C)^*w.
\tag{30}
$$

This bounds its pairing with $\nabla_Cf$ by $O(r^{-3/2})\|w\|_{\mathcal E}|\nabla_Cf|$. The other product-rule term uses $D_Cw$ against $D_Cj_Cf$, giving $O(r^{-1})\|w\|_{\mathcal E}|f|$. The leading fast pairing is exponentially small by (22). These observations prove the second line of (28), including its leading kinetic contribution.

The direct complex estimate is available because the normal map has no deformed child argument: its entire leading fast form remains the scalar multiple $e^sq_f$ in (15), which has the same fixed real vacuum. All error coefficients retain (10) and (14) under complex continuation. Thus the estimates use neither complex Gaussian integration contours nor a complex unitary transport of the fast section.

## Schur reduction

In the fixed orthogonal splitting write the actual form as

$$
\begin{pmatrix}
e^{-2s}T_C-z+E_R(s)&N_R(s)\\
M_R(s)&D_s-z
\end{pmatrix}.
\tag{31}
$$

Equation (28) implies

$$
\|E_R(s)\|_{\mathcal V_C\to\mathcal V_C^*}\le CR^{-1/2},
\qquad
\|M_R(s)\|_{\mathcal V_C\to\mathcal E^*}
+\|N_R(s)\|_{\mathcal E\to\mathcal V_C^*}\le CR^{-1}.
\tag{32}
$$

The exact form Schur complement is

$$
S_s(z)=e^{-2s}T_C-z+E_R(s)
-N_R(s)(D_s-z)^{-1}M_R(s).
\tag{33}
$$

Equations (26) and (32) bound the Schur product by $CR^{-2}$, proving (6). Reconstruction $w=(D_s-z)^{-1}(h_Q-M_R(s)f)$ occurs in the actual complementary form domain. The associated operator domain follows from its weak equation, without a separate formal differential-domain assertion.

For $s=i\theta$ and $z\notin e^{-2i\theta}[0,\infty)$, the reference Dirichlet Cartan Laplacian has form inverse bounded by

$$
\sup_{\lambda\ge0}\frac{1+\lambda}{|e^{-2i\theta}\lambda-z|},
\tag{34}
$$

independently of its slow cone boundary and inner radius. A Neumann series with (6) therefore supplies the actual local regular inverse for large $R$. Unlike a child channel, this step involves only a nonnegative self-adjoint Dirichlet Laplacian.

## Collar stability and scope

The same estimates apply to an actual regular overlap deformation if, after an explicit physical gauge alignment, its difference from (4) has value $O(|s||Y|^2/r)$, first derivative $O(|s||Y|/r)$, and second derivative $O(|s|/r)$, with the corresponding density bounds. The kinetic changes then have (10), and the potential change is at most $C|s|r|Y|^3$ plus smaller terms, by the derivative of (14). These are exactly the classes used in (28).

If the alignment is undone by an actual finite fermion multiplier $W_s$ with $W_s-I=O(|s||Y|/r)$ and $DW_s=O(|s|/r)$, its additional first-order and scalar terms have the same bounds, while its change of the leading linear fermion matrix is $O(|s||Y|)$. This is a stability statement under verified alignment bounds; it does not assert that unaligned local maps have identical first jets.

The note supplies the actual regular six-root local form, fixed-projection domain, complex complementary inverse, and retained Schur reduction. It contains no child cutoff and retains the complete Cartan Clifford and Weyl action. A global SU(4) deformation still requires the alignment and compatibility hypotheses just stated on every low-potential overlap, followed by the separate channel spectrum and Fredholm assembly.
