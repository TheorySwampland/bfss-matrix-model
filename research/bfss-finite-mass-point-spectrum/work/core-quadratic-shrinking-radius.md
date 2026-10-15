# Quantified shrinking-radius interface in the quadratic slice

This batch gives polynomial parameter bounds for the actual outer slice geometry, its reference-phase vacuum and finite source, and a new internal cluster row whose cost does not count its exponentially many labels. It also quantifies the internal selected vacuum, its ordinary Berry term, and the scalar cost over a growing descent depth. The complete native source/return estimate has not been quantified with the same parameters. Consequently this note does **not** assert a full ordinary canonical map for any prescribed power $a_N=N^{-c}$, and does not reach the Casimir scale $a_N=N^{-1/3}$.

These are new analytic derivations, pending independent review. They retain the actual matrices, physical domain, original Gram row, inherited centers and parent parameters. The [parameter-transfer construction](core-quadratic-parameter-transfer.md) supplies exact postfilter support and parameter dilation; the [bulk-radius descent](core-bulk-radius-descent.md) supplies the finite descent organization. Fixed-parameter native results are used only at their stated scope.

## Parameter and outer geometry

Work on a fixed annulus $r_0\le |y|\le R_0$. Constants may depend on $r_0,R_0$, but not on $N,a,k$. Put

$$
h=(N^2-1)^{-1},\quad s=\sqrt{(N^2-1)/N},\quad
\varepsilon=h/s,\quad \lambda=hs,\quad
\mathfrak m=hN^{-4/3}\asymp h^{5/3}.
\tag{1}
$$

An active quadratic split at threshold $a$ has $k\le C a^{-2}$, quadratic threshold $t\asymp a^2$ and buffered quadratic separation $\delta_a\asymp a^4$. Write the actual block tuple as $b=A\oplus B$, its full normal tuple as $z$, and $S_A=\sum_i A_i^2$, $S_B=\sum_i B_i^2$. After the actual support restoration of the preceding note, rescaling by the fixed annulus constants gives

$$
S_A\otimes I-I\otimes S_B\ge c a^4 I,
\qquad I\otimes S_B\le C a^2I.
\tag{2}
$$

Left and right actions are understood in the rectangular Hilbert space. Set

$$
\mathcal T=S_A\otimes I-I\otimes S_B,\quad
Lz=\sum_i(A_i z_i+z_iB_i),\quad
Vq=i(A_iq-qB_i)_i.
\tag{3}
$$

Up to the harmless factor $i$, $LV=\mathcal T$. The elementary inequality $(U+W)^*(U+W)\le2U^*U+2W^*W$, applied to the two column maps, gives

$$
LL^*,\ V^*V
\le 2(S_A\otimes I+I\otimes S_B)
=2\mathcal T+4I\otimes S_B
\le C a^{-2}\mathcal T.
\tag{4}
$$

No commutation among the $A_i$ or among the $B_i$ is used. Thus, for the exact horizontal inverse and oblique projection,

$$
\|\mathcal T^{-1}\|\le Ca^{-4},\quad
H=L^*\mathcal T^{-1},\quad \|H\|\le Ca^{-3},\quad
P_0=I-V\mathcal T^{-1}L,\quad \|P_0\|\le Ca^{-2}.
\tag{5}
$$

For the last bound, factor through $V\mathcal T^{-1/2}$ and $\mathcal T^{-1/2}L$, each of norm at most $Ca^{-1}$. Both constraint rows have least singular value at least $ca^3$, since $LV=\mathcal T$ and (4) imply $LL^*,V^*V\ge ca^6I$. Differentiating the actual inverse formula, rather than a commuting comparison, gives conservative structured bounds for the dimensionless modified selected symbol $T_f$:

$$
\|T_f\|\le Ca^{-4},\qquad
\|T_{f,1}\|_{\rm word}\le Ca^{-8},\qquad
\|T_{f,2}\|_{\rm word}\le Ca^{-12}.
\tag{6}
$$

Here a first derivative retains one rectangular Lie/Jordan insertion; a second retains two. The scalar coefficients multiplying these insertions are measured by the sum, or absolutely convergent integral, of their operator-norm products. Intrinsic normal-frame derivatives are included. The least constraint singular value in (5) controls the orthogonal normal-projector derivatives by $Ca^{-3}$ and $Ca^{-6}$; differentiating $H$ costs at most $Ca^{-6}$ and $Ca^{-10}$. Substitution into the actual kinetic column $C_f(I-HV^*)E_b$ and curvature column $B_{f1}-T_zB_{s0}$ proves (6).

## Buffered outer reference phase

The [uniform selected-frame construction](core-quadratic-uniform-frame.md) supplies a positive-measure spinor-label set with actual symbol lower bound $ca^{11/3}$, under its quantitative almost-commuting comparison. For a global ordinary coefficient one must also control the chosen Slater reference phase. At a commuting comparison point, excluding angular caps of radius $ca^{2/3}$ gives the one-particle reference-overlap bound $ca^{4/3}$. The determinant of the many-particle overlap is not used.

Let $\Pi$ be the occupied sign projection of the actual fermion matrix $iT_fJT_f^t$, and $\Pi_0$ its labelled reference space. The fermion gap is at least $ca^{22/3}$; (6) and the absolutely convergent sign-resolvent formula give a conservative variation bound $Ca^{-58/3}\|b-\widetilde b\|$. Hence an error $c a^{62/3}$ in the commuting comparison preserves a buffered positive-measure label set on which

$$
\sigma_{\min}(T_f)\ge ca^{11/3},\qquad
Q_0:=\Pi_0\Pi\Pi_0|_{F_0}\ge ca^{4/3}I.
\tag{7}
$$

The dimension-free comparison modulus in that construction is $C\kappa^{64/383}$. Thus the explicit sufficient curvature collar is

$$
\kappa\le c a^{128},\qquad
128\cdot\frac{64}{383}>\frac{62}{3}.
\tag{8}
$$

Here $\kappa$ is the actual bounded-background commutator control used there. Since the accepted force collar gives $\kappa\le C(s^{-1}+s^{-3}a^{-16})$, condition (8) holds eventually for $a=h^\gamma$, $0<\gamma<1/512$. This quantifies only this collar, not the complete map.

A scalar cutoff of the reference overlap across a fixed fraction of $a^{4/3}$ has derivative at most $Ca^{-62/3}$. The original selected-symbol cutoff costs $Ca^{-20/3}$. Normalizing their continuous square row over the positive-measure label set preserves these powers. A further buffered cutoff of (8) has derivative at most $Ca^{-128}$. The resulting sufficient outer scalar IMS budget is

$$
C h^2 a^{-256}.
\tag{9}
$$

The overlap and curvature tests are actual invariant functions. They do not define the output by replacing $b$ with a commuting tuple.

## Outer vacuum with explicit word mass

Choose

$$
\Lambda=C_{r_0,R_0}a^{-16}\ge2.
\tag{10}
$$

Equations (5)–(7) bound $T_f,T_f^{-1}$, its first two raw structured jets, $Q_0^{-1}$, and $k$ by $\Lambda$. The complete finite even source additionally contains actual shear, Gauss/density, normal quadratic curvature and graph Spin coefficients. Those coefficients are quantified below; they are not inferred merely from the oscillator gap.

For the real phase-space matrix $T_f$, put

$$
G=T_f^tT_f,\quad A=G^{1/2},\quad B=A^{-1},\quad
K=AJA,\quad D=(-K^2)^{1/2},\quad C=BDB.
\tag{11}
$$

The normalized bosonic probability has covariance $C/2$, and $\Lambda^{-4}I\le C\le\Lambda^4I$. The following table gives sufficient absolute word-mass bounds, with fixed spatial/spin multiplicities understood.

| Matrix | Order zero | Order one | Order two |
| --- | --- | --- | --- |
| $G$ | $\Lambda^2$ | $\Lambda^2$ | $\Lambda^2$ |
| $A$ | $\Lambda$ | $\Lambda^3$ | $\Lambda^7$ |
| $B$ | $\Lambda$ | $\Lambda^5$ | $\Lambda^9$ |
| $K$ | $\Lambda^2$ | $\Lambda^4$ | $\Lambda^8$ |
| $D$ | $\Lambda^2$ | $\Lambda^8$ | $\Lambda^{18}$ |
| $C$ | $\Lambda^4$ | $\Lambda^{10}$ | $\Lambda^{20}$ |

For a positive matrix $P\ge cI$, every differentiated square root is obtained from the absolutely convergent Sylvester inverse

$$
\mathcal L_P^{-1}X=\int_0^\infty e^{-tP}Xe^{-tP}\,dt,
\qquad \|\mathcal L_P^{-1}\|_{\rm word}\le(2c)^{-1}.
\tag{12}
$$

For example $A_1=\mathcal L_A^{-1}G_1$ and $A_2=\mathcal L_A^{-1}(G_2-A_1A_1-A_1A_1)$, which give the displayed powers. Product and inverse differentiation give every other row. The insertion structure is preserved by these integrals.

Write $C=\left(\begin{smallmatrix}X&Y\\Y^t&Z\end{smallmatrix}\right)$. The actual positive-at-zero Gaussian has exponent matrix $M=R+iI$, where $R=X^{-1}$, $I=-X^{-1}Y$. The bounds are

$$
(R_0,R_1,R_2)\lesssim(\Lambda^4,\Lambda^{18},\Lambda^{32}),\quad
(M_0,M_1,M_2)\lesssim(\Lambda^8,\Lambda^{22},\Lambda^{36}).
\tag{13}
$$

With $W=R^{-1/2}$, the normalized first creation matrix $WM_1W$ has word mass $C\Lambda^{26}$, and the normalized raw second matrix $WM_2W$ has mass $C\Lambda^{40}$. The second derivative of the **section** also contains products of first derivatives; its sufficient mass is $C\Lambda^{52}$. This distinction prevents replacing the section bound by the smaller raw-matrix bound.

For the actual Slater phase, $\Pi_1,\Pi_2$ have word masses $C\Lambda^4,C\Lambda^8$. Indeed differentiating the imaginary-axis sign integral gives resolvent words whose absolute integrals are controlled by

$$
\int_{\mathbb R}(g^2+t^2)^{-1}\,dt=\pi/g,
\qquad
\int_{\mathbb R}(g^2+t^2)^{-3/2}\,dt=2/g^2,
\quad g=\Lambda^{-2}.
\tag{14}
$$

The canonical reference frame is $U=\Pi\Pi_0Q_0^{-1/2}$. Its Berry trace is exactly

$$
\operatorname{Tr}(U^*U_\beta)
=\frac12\operatorname{Tr}_{F_0}
\left(Q_0^{-1}\Pi_0[\Pi,\Pi_\beta]\Pi_0\right).
\tag{15}
$$

This single trace word has mass $C\Lambda^5$, and its derivative has mass $C\Lambda^{10}$. There is no inverse determinant. The centered particle-hole kernel $(I-\Pi)\Pi_\beta\Pi$ has masses $C\Lambda^4,C\Lambda^8$.

Let $m_f=2k(N-k)$ denote the rectangular real color dimension. The color Casimir contraction costs $CN$, and the amplified trace-dual contraction has the same bound. The explicit insertions obey $\sum_a\|\mathsf T_a\|_{\rm HS}^2\le CNm_f$. A trace costs $Cm_f$, rather than the number of slow coordinates. Normal ordering the second Gaussian derivative gives creation degrees zero, two and four. These facts prove, for the actual uncut section $\Omega$,

$$
\sum_a\|(1-P)\partial_a\Omega\|^2\le C\Lambda^{52}Nm_f,
\quad
\sum_a\|\partial_a\Omega\|^2\le C\Lambda^{52}(Nm_f+m_f^2),
\quad
\|\Delta_b\Omega\|\le C\Lambda^{52}(Nm_f+m_f^2).
\tag{16}
$$

The last quantity is a norm, not its square. It includes the actual Gaussian phase and the reference Slater phase. There is no uncounted sum over $N^2$ slow coordinates.

## Actual finite source and its boundary

The complete leading finite source is the one in [the mass-coefficient construction](core-quadratic-mass-coefficient.md), equation (7). It consists of intrinsic transport and linear shear, full Gauss/density, normal quadratic curvature, $-\widehat E'S_1\Omega$, and the quadratic graph term $\tfrac12\theta_s(T_x^*T_xB_{s0})\Omega$. The exact graph relation is $T_z=-C_fHZ_z^*C_s^*$, not a truncated inverse of the moving slow coefficient.

To expose the parameter input, let $r=\max(1,\|(LV)^{-1}\|)$. The actual raw quadratic coefficients $V_\mu$, with their first and second structured jets, have respective bounds $Cr^2,Cr^3,Cr^4$. The reasons are the following finite words. The horizontal inverse has jets $r,r^2,r^3$; shear and the Gauss/density coefficient insert one such inverse; the graph double term contains $H^*H$; and $[S_1,\widehat E']$ contains the product of one graph factor and one modified fast factor. Differentiating each word once or twice raises its maximal inverse power by at most one per derivative. The normal quadratic curvature has no inverse. All Lie/Jordan insertions and slow Clifford indices remain explicit. Since $r\le Ca^{-4}$, the single parameter (10) covers these raw coefficients and both jets.

A raw bosonic quadratic coefficient of mass $\Lambda$ has normalized mass at most $C\Lambda^5$, because each position or momentum covariance map costs at most $C\Lambda^2$. The vacuum derivative therefore dominates the source mass. For the complete centered source $B_0=h\sum_\mu\theta_\mu n_\mu$, with **all** slow fermion indices retained, (16) gives

$$
\|B_0\|\le Ch\Lambda^{26}\sqrt{Nm_f},\qquad
\|\mathcal R_0\|\le Ch^2\Lambda^{52}(Nm_f+m_f^2),\qquad
\sum_a\|\partial_aB_0\|^2\le Ch^2\Lambda^{104}(Nm_f+m_f^2)^2.
\tag{17}
$$

Here $\mathcal R_0$ is the finite directional-identity residual. Its four types are $h^2\Delta\Omega$, $h^2V\partial\Omega$, $h^2(\partial V)\Omega$, and $h^2V^2\Omega$; their sufficient masses are respectively $\Lambda^{52},\Lambda^{31},\Lambda^5,\Lambda^{10}$. Formula (17) quantifies this finite column, not the complete differential source $QDJ$.

The uncut covariance bound also makes the fast cutoff condition explicit. A physical normal cutoff at radius $R_f$ has fixed-degree Gaussian tails bounded by a polynomial times

$$
\exp\left(Cm_f-cR_f^2/(\varepsilon\Lambda^4)\right).
\tag{18}
$$

For example $R_f=C\Lambda^4s^{-3/2}$ makes the exponent large relative to $m_f\le C\Lambda N$; the collar must separately remain inside the actual chart. A fixed-parameter $e^{-cN}$ estimate is not silently retained with the same $c$.

The still unquantified outer part is the joint native estimate for the complete metric differential source and its actual complementary row, the relative parity form of $C^*C$, and the returned finite pair. In the accepted notation these are the coefficients in

$$
\begin{gathered}
\|bf\|\le C_a(N^{-3/2}\|Sf\|+N^{-7/4}\|f\|),\qquad
\|rw\|\le C_a(N^{-3/2}\sqrt{\mathcal Q}+N^{-7/4}\sqrt{\mathcal M}),\\
\|W_{\rm parity}\|\le C_a s^{-1/2},\qquad
\|Y_0^*\mathscr M_2Y_0f\|\le C_a h(\|Sf\|+\|f\|).
\end{gathered}
\tag{19}
$$

The last formula retains the full differential metric and moving one-pair trial $Y_0=E'^\dagger B_0$. Equation (17) is useful input to these bounds, but does not by itself quantify their complete coefficient banks, analytic normal remainder and native return. In particular no $C_a\le a^{-p}$ is asserted in (19). The minimal-domain regularization constants used only at fixed $N$ are not this obstacle; the uniform physical source/return constants are.

## Single-spectrum internal cluster row

There is a new polynomial-cost alternative to a recursive cluster decision. Let $A=(A_i)_{i=1}^9$ be an actual Hermitian tuple of rank $k\le K$, and set

$$
\delta=\left(\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2\right)^{1/2},
\qquad \delta\le c\tau^2/K^2.
\tag{20}
$$

For $n\in S^8$, let $H_n=n\cdot A$, with adjacent ordered gaps $g_j$. Choose a fixed angle function $\vartheta$ equal to zero below $1$ and $\pi/2$ above $2$. For a subset $S\subset\{1,\ldots,k-1\}$, define

$$
w_S=\prod_{j\in S}\sin\vartheta(g_j/\tau)
\prod_{j\notin S}\cos\vartheta(g_j/\tau),\quad
\sum_Sw_S^2=1,\quad
\sum_S|\nabla w_S|^2\le CK/\tau^2.
\tag{21}
$$

The mixed derivatives cancel because $\sin\vartheta\,d\sin\vartheta+\cos\vartheta\,d\cos\vartheta=0$. Thus the $2^{k-1}$ labels do not multiply the derivative cost. Ordered eigenvalue Lipschitz bounds justify weak derivatives at internal crossings.

Every active split gives actual spectral leaf projectors $P_\alpha$, separated by more than $\tau$, with each leaf interval width at most $2K\tau$. Put $b_i=\sum_\alpha P_\alpha A_iP_\alpha$, $e_i=A_i-b_i$. The full-spectrum entry identity for $[H_n,A_i]$ gives

$$
|e|\le C\delta/\tau,\qquad
\Delta_{\rm leaf}\le\delta+C\delta^2/\tau^2\le2\delta,\qquad
\sum_\alpha\|\dot P_\alpha\|_{\rm HS}^2\le C\tau^{-2}|\dot A|^2.
\tag{22}
$$

Here $\Delta_{\rm leaf}$ is the total Hilbert–Schmidt curvature of all actual leaves. In a Kato-transported leaf frame,

$$
\nabla(P_\alpha A_iP_\alpha)
=P_\alpha\dot A_iP_\alpha+P_\alpha[A_i,[\dot P_\alpha,P_\alpha]]P_\alpha,
\qquad
|\nabla b|\le C(1+\delta/\tau^2)|\dot A|.
\tag{23}
$$

The second term has one exterior $A_i$ row and is bounded by $|e|\,|\dot P_\alpha|$. This removes the inappropriate full-radius factor $|A|/\tau$.

A commuting comparison is used only to prove that an actual acceptance test has a positive normalization denominator. The explicit finite-rank modulus from the preceding parameter-transfer note is

$$
\|A-\widetilde A\|_{\rm HS}\le17K^2\sqrt\delta=:\epsilon.
\tag{24}
$$

For at least half the axes, every comparison joint-eigenvalue difference satisfies $|d|\le CK^2|n\cdot d|$. This follows by excluding at most $K^2$ equatorial bands of width $cK^{-2}$. On any actual leaf interval, choose a nearby comparison eigenvalue $h_0=n\cdot x_0$. Then

$$
\sum_i(\widetilde A_i-x_{0,i})^2\le CK^4(\widetilde H_n-h_0)^2,
\qquad
\|(\widetilde H_n-h_0)P_\alpha\|\le2K\tau+2\epsilon.
\tag{25}
$$

Combining these operator inequalities and subtracting the actual trace center gives the actual leaf column-radius bound $CK^3\tau$ under (20). No derivative, smooth selection or substitution of $\widetilde A$ is used.

Let $B_S$ be the largest actual centered leaf column radius. Multiply $w_S$ by a fixed cutoff equal to one for $B_S\le C_0K^3\tau$, and zero above $2C_0K^3\tau$. Square-normalize the resulting row in $L^2(S^8;\ell^2_S)$. Its normalization lies between $1/\sqrt2$ and $1$, and (21), (23) give

$$
\int\sum_S f_{n,S}^2\,dn=1,\quad
\int\sum_S|\nabla f_{n,S}|^2\,dn\le CK/\tau^2,
\quad \rho_{\rm leaf}\le CK^3\tau.
\tag{26}
$$

This is an exact scalar Gram row on the original coefficient. The split projectors are only used where their gap exceeds $\tau$; the sine factor vanishes before a forbidden splitting boundary. The row therefore extends as a Lipschitz multiplier on the physical form domain. It is gauge invariant, translation invariant and spatially covariant after integrating $n$. It preserves every inherited center and the total trace constraint. Its ordinary physical IMS cost is $CKh^2/\tau^2$.

## Actual internal symbol and phase

The accepted center contraction of each actual leaf remains inside its convex spectral interval. Distinct leaf components retain their separating gap $\tau$. Write $M=CK^3$, so each leaf column radius is at most $M\tau$. For a pair orbit map $V$, put $G=V^*V$, $H=VG^{-1}$, $P=VH^*$, $N_\perp=I-P$. The balanced identities are

$$
DH[U]=N_\perp UG^{-1}-HU^*H,\qquad
DP[U]=N_\perp UH^*+HU^*N_\perp.
\tag{27}
$$

Since $\sigma_{\min}(V)\ge\tau$, differentiating these identities gives, for $j=1,2,3$,

$$
\|D^jP\|\le c_j\tau^{-j},\quad
\|D^jH\|\le c_j\tau^{-j-1},\quad
(c_1,c_2,c_3)=(2,8,48).
\tag{28}
$$

For the actual path variable $t\in[0,1]$, differentiated unitary Kato transport yields normal-frame bounds $E_b=O(M/\tau)$, $E_{bb}=O(M^2/\tau^2)$, $E_t=O(M)$, $E_{bt}=O(M^2/\tau)$, $E_{bbt}=O(M^3/\tau^2)$. No exponential Gronwall factor is needed. The initial center frame is the direct rotation on the hemisphere $n\cdot d>0$, whose denominator $1+n\cdot d/|d|$ is at least one.

The actual graph-curvature modification is $W=B+C_fHK_\kappa$, with $K_\kappa z=T_z^*C_s^*\kappa$. Under $\Delta_{\rm leaf}\le c\tau^2$, its derivatives follow by differentiating this product, including $\kappa(t)=t^2\kappa(1)$. Dividing each pair potential column by its own center distance $d\ge\tau$, the actual normalized symbol obeys

$$
\begin{array}{c|rrrrrr}
& T&T_b&T_{bb}&T_t&T_{bt}&T_{bbt}\\ \hline
\text{bound}&CM&CM^2/\tau&CM^3/\tau^2&CM^2&CM^3/\tau&CM^4/\tau^2.
\end{array}
\tag{29}
$$

This retains the derivative of the curvature modification. In particular the mixed bound does not differentiate a commuting comparison.

There are at most $K^2$ comparison-root paths. Excluding angular tubes of radius $cK^{-2/7}$ around their arcs leaves a positive-measure selected-spinor set. Root lengths are between $cd/M$ and $CMd$, so the commuting lower symbol bound is $\alpha=cM^{-1}K^{-2/7}=cK^{-23/7}$. The actual perturbation, after an orthogonal identification of the normal ranges, is at most $C(M\epsilon_{\rm cmp}+\Delta_{\rm leaf}/\tau^2)$, where $\epsilon_{\rm cmp}\le17K^2\sqrt{\Delta_{\rm leaf}/\tau^2}$. Hence

$$
\Delta_{\rm leaf}/\tau^2\le cK^{-18}
\quad\Longrightarrow\quad
\sigma_{\min}(T)\ge\alpha=cK^{-23/7},\quad
E'^2\ge cK^{-46/7}\lambda\tau(1-P).
\tag{30}
$$

The integer exponent $18$ is stronger than the sufficient $116/7$. This is a genuine growing-rank frozen-gap statement.

For completeness the physical phase can also be quantified. There are $n_f\le CK^2$ normal coordinates. The actual Williamson change has norm and inverse norm at most $\gamma=C M/\alpha$. On occupation at most eight, a differentiated normalized charge $E_i$ has norm at most $Cn_f\gamma\|T_i\|$. The reduced inverse on the vacuum complement has norm $C/\alpha$ and preserves the total occupation cutoff. The exact rank-one projection identities are

$$
P_i=-RE_iP-PE_iR,\qquad
R_i=-RE_iR+R^2E_iP+PE_iR^2.
\tag{31}
$$

Up to three derivatives, these finite words need occupation at most six. Applying (29) gives projection powers $K^{123/7},K^{246/7},K^{369/7}$ at orders one, two, three, with the respective powers of $\tau^{-1}$. Kato transport along the whole path has first base derivative $CK^{246/7}/\tau$ and second base derivative $CK^{492/7}/\tau^2$. Returning to physical normal coordinates adds quadratic frame and dilation generators bounded by $C(n_f+8)\gamma^2$ times their coefficient norm. Summing the physical base coordinates therefore proves

$$
\|\nabla_bJ\|\le CK^{37}/\tau,\qquad
\|\nabla_b^2J\|\le CK^{73}/\tau^2,\qquad
\|h\,c(db)\langle J,dJ\rangle\|\le CK^{38}h/\tau.
\tag{32}
$$

The last bound is safe for the complete ordinary slow principal row; the scalar Berry Clifford identity alone improves $K^{38}$ to $K^{37}$. The selected-label square row has derivative cost $CK^{19}/\tau^2$, obtained by differentiating the whole-path singular minimum across a fixed fraction of $\alpha$. Taking a minimum over the compact path adds no time-grid count.

For a physical normal cutoff radius $R_f$, the sufficient cut-section condition is

$$
\frac{R_f^2\tau}{\gamma^2\varepsilon}
\ge C\left(K^2+|\log h|+\log(2+K/\tau)\right),
\qquad \gamma\le CK^{44/7}.
\tag{33}
$$

Indeed the tail is a polynomial times $\exp(CK^2-cR_f^2\tau/(\gamma^2\varepsilon))$. Increasing the absolute constant covers the fixed number of derivatives in (32).

The phase retains the exact residual gauge law: the center Fock character $\det(\operatorname{Hom})^{-8}$ cancels the filled-eight-spin character $\det(\operatorname{Hom})^8$. All actual transport operations are equivariant, so every stabilizer fixes the line and $J^*\psi$ is an ordinary physical coefficient. For the complete residual Lie algebra, a unit-generator fast Gauss expectation is at most $CK^{15}$, and its aggregate norm is at most $CK^{16}$, by the same quadratic-word estimate. Neither quantity is set to zero separately from the vertical Berry term.

## Range of the quantified pieces

There is an explicit useful polynomial range for the scalar and phase interfaces, conditional on a paid actual internal curvature bound. Suppose

$$
\delta\le C h^{7/24},\qquad
\tau=A K^9h^{7/48},\qquad
K\le C a^{-2},\quad a=h^\gamma,
\tag{34}
$$

with $A$ a sufficiently large absolute constant. Then (22) supplies the stronger collar in (30). The leaf radius is $CK^{12}h^{7/48}$, and the selected scalar and ordinary Berry costs are respectively

$$
CK^{19}h^2/\tau^2\le CK h^{41/24},\qquad
(CK^{38}h/\tau)^2\le CK^{58}h^{41/24}.
\tag{35}
$$

Thus a single such scalar/phase interface has squared cost $o(\mathfrak m)$ for $K\le h^{-\sigma}$, $\sigma<1/1392$. The cutoff condition (33) is satisfied by $R_f=c\tau^{7/4}$ in this range, and this radius remains inside $R_f\le c\tau/M$. These statements do not quantify a complete native projection onto $J$.

The exact restored bulk support from the preceding note is

$$
|B^\circ|\le R\sqrt{1-kt/2},\qquad
\sum_iB_i^2\le tR^2,\qquad
\|\sum_i\operatorname{ad}_{B_i}\gamma^i\|\le aR/\sqrt2.
\tag{36}
$$

The last bound is an absolute bound at the parent radius $R$. Relative to the bulk's own norm it contains the factor $R/|B^\circ|$, so it cannot be reused unchanged near a very small bulk. At a fixed positive terminal radius $\rho$, the geometric count is

$$
L\le Ca^{-2}\log(R_0/\rho),\qquad
D\le Ca^{-4}\log(R_0/\rho).
\tag{37}
$$

The exact rank-change dilation inflates the next ordinary radius by $1+O(D/N)$; retaining the shrink at scale $a^2$ requires this inflation to be budgeted, rather than ignored. All of these geometric inequalities hold for the actual coefficient and commute with the internal contraction on $B^\circ$.

Over $L=O(a^{-2})=O(K)$ stages with a fixed radius ratio, the sums of the displayed internal squared phase costs are $CK^{59}h^{41/24}$, and the outer scalar IMS sum is $Ch^2a^{-258}$. Conservatively accumulating the charge errors serially costs one further factor $L$, giving $CK^{60}h^{41/24}$ and $Ch^2a^{-260}$. These stronger bounds are still $o(\mathfrak m)$, the collar (8) holds, and $D/N=o(a^2)$, under the concrete sufficient subsystem choice

$$
0<\gamma<1/4096,\qquad a=h^\gamma.
\tag{38}
$$

This statement concerns the displayed scalar and phase remainders, not their cross term against the ordinary energy. Since the squared norm of their serial sum is $o(\mathfrak m)$ under the stronger bounds just stated, one final Young parameter tending sufficiently slowly to zero makes their energy contribution $o(\mathfrak m)$ while keeping leading energy factor $1+o(1)$.

The premise $\delta\le Ch^{7/24}$ in (34) must itself be obtained with a uniform paid constant on the growing-$K$ coefficient. Its fixed-$K$ version does not supply that assertion. Similarly, a refresh window at energy $T_j\mathfrak m$ requires the actual force theorem on that window; the window is not replaced by pure mass energy when bounding its tail.

## Remaining native obstruction

The new internal row removes an exponential label-count cost and gives actual polynomial geometry, phase, scalar IMS and frozen gap. The outer calculation gives structured vacuum jets and the complete finite even column with explicit powers. The remaining proof obligation is a **joint** quantified native estimate: complete differential source and row, relative inverse/range, full coarea/Spin/Gauss remainder, and ordinary returned coefficient, on a common growing-rank tube and refreshed window.

For the internal construction the gap/source comparison must retain weighted pair distances. Bounding every covariance by the smallest gap and every potential by the largest center distance would introduce an extra $\tau^{-1/2}$, which exceeds the available mass margin at $\tau\asymp h^{7/48}$. The needed estimate is therefore not supplied by the raw singular gap alone. The exact finite-distance weights in the accepted ordinary terminal-charge comparison have to survive through the complete native source and complementary inverse.

The fixed-parameter canonical theorem remains valid, including its positive original Gram interface, ordinary domain and exact centers. What is still unavailable is a displayed common $P(a,K)$ replacing all its constants with the prescribed $h$-powers unchanged. Without it, neither the original diagonal shrinking choice nor the subsystem example (38) is a theorem for a full $a_N=N^{-c}$ canonical descent. The maximal fully established global scope here remains the accepted fixed-$a$, finite-depth map and its nonquantitative diagonal continuation. The new quantitative interfaces identify the remaining coefficients that must be controlled to improve that scope.

## Sixty-fifth-batch continuation

The sixty-fifth-batch continuation records the complete quantified native source and return, its genuine shrinking-parameter range and the exact remaining limit of the canonical comparison. See the [new derivation](core-quadratic-uniform-native-return.md).
