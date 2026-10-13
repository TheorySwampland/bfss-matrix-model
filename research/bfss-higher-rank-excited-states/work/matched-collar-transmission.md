# Matched collar transmission

Date: 2026-10-14. Batch 030. Status: an exact Hermitian comparison for the actual high-boundary Schur lift, a quantitative conservative spectral-window transmission certificate, exclusion of a pure interior-pole coordinate from the Hermitian matching kernel, and a threshold-safe physical norm identity on the entire radiation-free coordinate space. No BFSS conormal spectral window or radiation singular value is evaluated here. The positive point-spectrum question remains unresolved; the new deductions await independent review.

The unit [ENTRY.md](../ENTRY.md) was read in full. The inputs are the actual [finite core radiation matrix](finite-core-radiation-matrix.md), the smooth actual radiation rows in [BFSS boundary radiation](bfss-boundary-radiation-rank.md), the fixed-coordinate form construction in [matching kernel energy derivative](matching-kernel-energy-derivative.md), and the complete-collar result in [stationary core transmission](stationary-core-transmission.md). The [entry residual certificate](bfss-entry-residual-certificate.md) specifies how actual matrix and local reconstruction errors can be enclosed. No compact core quasimode is assumed to belong to a matching kernel.

## Result

Fix an allowed finite ordinary reducing sum for SU(3), an energy $E>0$, and the actual smooth interface. A fixed conjugation sign can be retained. Include the entire interior Dirichlet pole space $Z_E$, every threshold channel, and the complete eliminated exterior response. Let

$$
\widehat M=\widehat H-iR^*R,
\qquad \widehat H=\widehat H^*,
\qquad R=T_{\partial,E},
\tag{1}
$$

where $R$ is extended by zero on $Z_E$. The operator in (1) acts as a form on $H^{1/2}(\Sigma)\oplus Z_E$. Choose the established finite projection $\Pi=P_L\oplus I_{Z_E}$ and put $Q=1-\Pi$. In particular $Q$ contains boundary coordinates only. The Hermitian high block and its exact lift are

$$
G=Q\widehat H Q>0,
\qquad
\mathcal L_H=\Pi-G^{-1}Q\widehat H\Pi.
\tag{2}
$$

Define three actual operators:

$$
S=\mathcal L_H^*\widehat H\mathcal L_H,
\qquad F=R\mathcal L_H,
\qquad K=RQG^{-1}QR^*\ge0.
\tag{3}
$$

Here $S$ is a finite Hermitian matrix, $F$ is its lifted radiation map, and $K$ acts only on the finite open-amplitude space. With the original dissipative high lift $\mathcal L$, finite matching matrix $M=A-iT^*T$, and flux-normalized radiation matrix $T$, the exact comparison is

$$
\boxed{\begin{aligned}
T&=(I-iK)^{-1}F,\\
\mathcal L&=\mathcal L_H+iG^{-1}QR^*T,\\
M&=S-iF^*(I-iK)^{-1}F,\\
A&=S+T^*KT.
\end{aligned}}
\tag{4}
$$

Consequently, writing $\kappa=\|K\|$,

$$
\begin{aligned}
\|Fx\|^2&=\|Tx\|^2+\|KTx\|^2,\\
\|(\mathcal L-\mathcal L_H)x\|_G^2
&=\langle Tx,KTx\rangle\le\kappa\|Tx\|^2,
\qquad \|q\|_G^2=\langle q,Gq\rangle.
\end{aligned}
\tag{5}
$$

Thus the correction to the Hermitian high lift is controlled by radiation itself. There is no error proportional to the unknown core norm that must be absorbed through the exponential complete-collar coverage constant.

On the radiation-free space $N=\ker T=\ker F$, the two lifts coincide, and the complete conormal residual is exactly Hermitian:

$$
\boxed{\quad
\mathcal L n=\mathcal L_H n,
\qquad An=Sn,
\qquad P_NA^2|_N=P_NS^2|_N.
\quad}
\tag{6}
$$

Equation (6) retains the whole residual, including its component transverse to $N$. It permits computing the existing radiation-free mixing certificate with the positive Hermitian high inverse $G^{-1}$; the dissipative inverse drops out exactly. It does not make that certificate positive without an actual calculation.

The physical norm result is also stronger than a derivative restricted to an already existing eigenfunction. Let $\Psi_E$ be the actual matching reconstruction and let $\psi_n=\Psi_En$ for $n\in N$. Every such vector is square-integrable, including its closed and threshold components, even when $An\ne0$. In the fixed-coordinate upper-half-plane chart,

$$
\boxed{\quad
\lim_{\substack{z\to E,\ \operatorname{Im}z>0\\
|z-E|\le C\operatorname{Im}z}}
\frac{\langle n,[M(z)-M(E)]m\rangle}{z-E}
=-\langle\psi_n,\psi_m\rangle,
\qquad n,m\in N.
\quad}
\tag{7}
$$

The derivative contains the full physical reconstruction norm before either the low conormal or pole row is set to zero. A monotone finite-height formula for that norm is given below.

## Exact high-boundary comparison

All adjoints below use the physical boundary $L^2$ pairing and the interior-pole $L^2$ pairing, with the boundary expressions interpreted on their form spaces. The established boundary estimate gives

$$
\langle q,Gq\rangle\ge c_D\|q\|_{H^{1/2}(\Sigma)}^2,
\qquad q\in QH^{1/2}(\Sigma),
\tag{8}
$$

for a positive $c_D$. Thus $G^{-1}$ maps the high form dual to the high form domain. The actual dissipative high block is $D=G-iQR^*RQ$.

For a low coordinate $x$, set $z_H=\mathcal L_Hx$. Its Hermitian high row is zero and its radiation is $Fx$. If $z=z_H+q$ is to satisfy the dissipative high equation, then

$$
Gq-iQR^*Rz=0.
\tag{9}
$$

Set $t=Rz$. Equations (9) and (3) give $q=iG^{-1}QR^*t$ and

$$
t=Fx+iKt,
\qquad t=(I-iK)^{-1}Fx.
\tag{10}
$$

Since $K$ is Hermitian nonnegative, $I-iK$ is invertible with inverse norm at most one. Uniqueness of the dissipative high equation identifies this $z$ with $\mathcal Lx$ and $t$ with $Tx$. This proves the first two lines of (4) directly on the actual form domain.

To calculate its low residual, use $\mathcal L_H^*\widehat H Q=0$ and $\mathcal L_H^*R^*=F^*$. The vanishing high row gives

$$
M=\mathcal L_H^*\widehat M\mathcal L
=S-iF^*(I-iK)^{-1}F.
\tag{11}
$$

Because

$$
(I-iK)^{-1}=(I+iK)(I+K^2)^{-1},
\tag{12}
$$

the real and imaginary parts are

$$
A=S+F^*K(I+K^2)^{-1}F=S+T^*KT,
\qquad T^*T=F^*(I+K^2)^{-1}F.
\tag{13}
$$

The norm identities (5) follow from (10) and $q=iG^{-1}QR^*Tx$. The equality in (6) holds as an equality of complete finite vectors, not only after compression back to $N$.

Threshold rows make no contribution to $R$. They remain in $\operatorname{Re}\Lambda_{\rm ext}^+$, hence in $G$, $S$, and every Poisson reconstruction used here. The high block includes the entire complementary boundary response. No finite list of closed modes replaces that response.

## Quantified boundary tail

The comparison has a small parameter controlled by actual boundary radiation rows. Write the boundary block of $\widehat H$ as $H_b=B+C_b$, where $B=(1-\Delta_\Sigma)^{1/2}$ and $c_0\ge\|C_b\|_{L^2\to L^2}$. For $L>c_0$,

$$
G\ge(L-c_0)I\quad\hbox{on }QL^2(\Sigma).
\tag{14}
$$

Consequently

$$
\boxed{\quad
0\le K\le\frac{RQ R^*}{L-c_0},
\qquad
\kappa\le\frac{\|QR^*\|^2}{L-c_0}.
\quad}
\tag{15}
$$

The actual row formula is $R^*c=\sum_a c_aq_a$, where each $q_a$ is the smooth conormal trace of an actual adjoint exterior scattering test. Hence, for any fixed $t\ge0$,

$$
\kappa\le\frac{L^{-2t}}{L-c_0}
\|B^tR^*\|^2.
\tag{16}
$$

All quantities in (15)--(16) are at the fixed energy and fixed interface. In particular $\kappa\to0$ as the boundary cutoff increases. This is a high-boundary estimate and requires no limit in the physical interface radius. The smooth-row derivative norms, $c_0$, and numerical boundary tails still need certified values for a quantitative computation.

Enlarging $L$ also changes $S$, $F$, and their finite coordinate norm. Their spectral gap or radiation singular value cannot be held fixed by declaration. Equation (16) supplies a controllable correction, not an argument that enlarging the auxiliary dimension removes a physical joint kernel.

## Conservative spectral-window certificate

The comparison gives a smaller concrete target than assembling all entries of the dissipative Schur matrix. Fix $\delta>0$ and let

$$
P_\delta=\mathbf1_{[-\delta,\delta]}(S).
\tag{17}
$$

Suppose the actual conservative conormal modes in this window satisfy the certified radiation inequality

$$
\|Fv\|\ge f_\delta\|v\|,
\qquad v\in\operatorname{Ran}P_\delta,
\qquad f_\delta>0.
\tag{18}
$$

Only this spectral window needs its radiation columns resolved. An interval calculation may enclose a slightly larger window to avoid a cutoff ambiguity. If its dimension exceeds the radiation rank, (18) is impossible and this particular certificate is inconclusive.

For $x\in\ker A$, the fourth line of (4) gives

$$
Sx=-T^*KTx,
\qquad
\|(1-P_\delta)x\|
\le a_\delta\|Tx\|,
\qquad
a_\delta=\frac{\|T\|\kappa}{\delta}.
\tag{19}
$$

Combining (18), $FP_\delta x=Fx-F(1-P_\delta)x$, and (5), one obtains

$$
\boxed{\quad
\|x\|\le C_\delta\|Tx\|\quad(x\in\ker A),
\qquad
C_\delta=
\frac{\sqrt{1+\kappa^2}}{f_\delta}
\left(1+\frac{\|F\|a_\delta}{\sqrt{1+\kappa^2}}\right)
+a_\delta.
\quad}
\tag{20}
$$

Equivalently $C_\delta=f_\delta^{-1}[\sqrt{1+\kappa^2}+\|F\|a_\delta]+a_\delta$. The bound $\|T\|\le\|F\|$ makes $a_\delta\le\|F\|\kappa/\delta$ available without computing the dissipative inverse. If $P_\delta=0$, omit the term containing $f_\delta^{-1}$ and use $C_\delta=a_\delta$. In this case $S$ is already invertible and the physical joint kernel is absent; (19) additionally controls any nonzero Hermitian matching kernel.

Here is the corresponding physical collar estimate. Let $\mathcal P_E(b,a)$ denote the complete piecewise interior/exterior reconstruction before high-row elimination, and put $\mathcal U_E=\mathcal P_E\mathcal L_H$. On the full bounded exterior collar $\mathcal O_E$ of the core-coverage note define

$$
C_H=\|\mathbf1_{\mathcal O_E}\mathcal U_E\|,
\qquad
C_Q=\sup_{0\ne q\in QH^{1/2}}
\frac{\|\mathbf1_{\mathcal O_E}\mathcal P_E(q,0)\|_2}{\|q\|_G}.
\tag{21}
$$

Both constants are finite by the actual local Poisson bounds and (8). The full reconstruction, not a retained-channel coefficient, occurs in (21). Equation (4) gives

$$
\Psi_Ex=\mathcal U_Ex
+i\mathcal P_E\bigl(G^{-1}QR^*Tx,0\bigr).
\tag{22}
$$

Thus (5) and (20) prove the stationary transmission estimate

$$
\boxed{\quad
\|\mathbf1_{\mathcal O_E}\Psi_Ex\|_2
\le\bigl(C_HC_\delta+C_Q\sqrt\kappa\bigr)\|Tx\|,
\qquad x\in\ker A.
\quad}
\tag{23}
$$

The same proof works with the collar replaced by the full bounded region defining the physical core norm. Alternatively (23) combines with the existing complete-collar coverage estimate. In either form the high-boundary correction is an exact radiation-controlled term. The unknown positive number in this certificate is (18), together with the actual conservative spectral window used to select its columns; no uncontrolled $O(R^{-1/2})$ error is multiplied by $e^{CR^3}$.

This is a sufficient certificate, not its evaluation. It differs computationally from testing $T$ on an unknown $\ker A$: it first solves the positive Hermitian high problem, locates a spectral window of the concrete Hermitian conormal matrix $S$, and evaluates the actual radiation columns on that window. The finite-row, infinite-boundary-tail, and local Poisson errors can be enclosed by the existing residual construction, using $G$ in place of the dissipative high block. If (18) fails, neither existence nor absence follows.

## Interior pole coordinate

There is an unconditional restriction on the Hermitian matching kernel at an interior Dirichlet pole. Write the exact pole-augmented Hermitian operator as

$$
\widehat H=
\begin{pmatrix}H_b&C^*\\ C&0\end{pmatrix},
\qquad Z_E=\ker(H_{{\rm int},D}-E).
\tag{24}
$$

The zero lower-right block in (24) applies at the specified pole energy only. Every vector in $Z_E$ is retained; no division by a pole eigenvalue is made. Direct Hermitian elimination yields

$$
S=
\begin{pmatrix}P_LH_bP_L&P_LC^*\\ CP_L&0\end{pmatrix}
-\begin{pmatrix}P_LH_bQ\\ CQ\end{pmatrix}
G^{-1}\begin{pmatrix}QH_bP_L&QC^*\end{pmatrix}.
\tag{25}
$$

In particular an input $(0,a)$ has a generally nonzero high-boundary trace and radiation,

$$
\mathcal L_H(0,a)=(-G^{-1}QC^*a,a),
\qquad F(0,a)=-RQG^{-1}QC^*a.
\tag{26}
$$

Realize $G$ as the positive self-adjoint operator associated with its form on $QL^2(\Sigma)$. Set

$$
U=G^{-1/2}QC^*,\qquad V=RQG^{-1/2},\qquad K=VV^*.
\tag{27}
$$

The pole conormals are smooth, so these maps are defined even before using their form-dual interpretation. From $S_{ZZ}=-U^*U$, $F_Z=-VU$, and (13),

$$
\boxed{\quad
A_{ZZ}=-U^*[I+(V^*V)^2]^{-1}U
\le-\frac{1}{1+\kappa^2}U^*U.
\quad}
\tag{28}
$$

Indeed, with $J=V^*V$, the identity $V^*K(I+K^2)^{-1}V=J^2(I+J^2)^{-1}$ gives (28). All operators containing $V$ have finite rank.

If $A(0,a)=0$, its pole quadratic pairing and (28) imply $QC^*a=0$. Equations (26) then give zero high correction and zero radiation. The remaining low boundary row is $P_LC^*a=0$. Hence $C^*a=0$ on the complete boundary. The interior eigenfunction $a$ has both zero Dirichlet trace and zero conormal; elliptic Cauchy uniqueness for the actual polynomial matrix operator forces $a=0$. Therefore

$$
\boxed{\quad
\ker A\cap(0\oplus Z_E)=\{0\},
\qquad
\dim\ker A\le\operatorname{rank}P_L.
\quad}
\tag{29}
$$

The estimate concerns the exact pole space in (24). If a larger near-pole spectral window is retained, its lower-right block is $H_{{\rm int},D}|_Z-E$ and cannot be replaced by zero; the pure-pole proof applies to its exact eigenspace at $E$ only. Equations (1)--(23) remain valid with the entire correctly retained Hermitian block.

## Radiation-free conormal derivative

Freeze the interface, boundary cutoff, and pole space $Z_E$ at the specified energy. Let

$$
Ju=(P_L\operatorname{tr}_\Sigma u,\ P_{Z_E}u_{\rm int}),
\qquad
\mathscr D_0=\ker J\cap D(q_H),
\tag{30}
$$

and let $H_0$ be the self-adjoint reference operator defined by the restricted form on $\mathscr H_0=(Z_E\text{ extended by zero})^\perp$, with orthogonal projection $P_0$. The actual reference construction shows that $H_0$ has no eigenvector at $E$: its homogeneous high-boundary equation is coercive and the exact interior pole coordinate has been removed from $\mathscr H_0$.

For $n\in N$, the outgoing field $\psi_n=\Psi_En$ is in the full physical form domain and in $L^2$. This uses the actual radiation-free weighted bootstrap and complementary reconstruction. It satisfies

$$
J\psi_n=n,
\qquad q_H(v,\psi_n)-E\langle v,\psi_n\rangle=0
\quad(v\in\mathscr D_0).
\tag{31}
$$

Neither $An=0$ nor the low pole compatibility equation is needed in (31): all remaining defects are paired through $Jv=0$.

For $\operatorname{Im}z>0$, subtract (31) from the fixed-coordinate Poisson equation. The difference has zero coordinate, so the reference resolvent gives

$$
\boxed{\quad
\Psi_zn=\psi_n+(z-E)(H_0-z)^{-1}P_0\psi_n,
\qquad n\in N.
\quad}
\tag{32}
$$

This identity extends the previous genuine-kernel formula to the whole radiation-free space. Taking the coordinate extension for a row $n$ to be $\psi_n$, the pairing of $\psi_n$ with $\Psi_zm-\psi_m$ in the real form $q_H-E$ vanishes by (31) and Hermitian symmetry. Hence

$$
\boxed{\begin{aligned}
\langle n,[M(z)-M(E)]m\rangle
={}&-(z-E)\langle\psi_n,\psi_m\rangle\\
&-(z-E)^2\langle P_0\psi_n,
(H_0-z)^{-1}P_0\psi_m\rangle,
\qquad n,m\in N.
\end{aligned}}
\tag{33}
$$

There is no constant-kernel assumption in (33): $N$ is frozen at the single real energy $E$. The no-atom statement for $H_0$ and bounded convergence of $(z-E)/(\lambda-z)$ under non-tangential approach prove (7). The limiting Gram matrix is strictly positive because $J\psi_n=n$.

At an interior pole, the neighboring augmented form contains $(E-z)I_{Z_E}$, not an identically zero pole block. It is precisely this term that includes the norm of $P_{Z_E}\psi_n$ in (33). The exterior part includes the physical fast and closed complement, so replacing it by a norm of retained radial coefficients would be incorrect.

## Finite-height physical metric

The same identity supplies a positive approximation to the entire radiation-free physical Gram. Let $\mathcal G_N$ be the form $\langle\psi_n,\psi_m\rangle$ on $N$, and define

$$
\mathcal G_{N,\eta}
=-\frac1\eta P_N\operatorname{Im}M(E+i\eta)|_N,
\qquad \eta>0.
\tag{34}
$$

For the upper-half-plane reconstruction, the exact form identity is $-\operatorname{Im}\langle x,M(z)x\rangle=(\operatorname{Im}z)\|\Psi_zx\|^2$. Let $\mathcal W:N\to\mathscr H_0$ be $\mathcal Wn=P_0\psi_n$, and let $\mathcal A_Zn=P_{Z_E}\psi_n$. Equation (32) and the spectral theorem therefore give

$$
\boxed{\begin{aligned}
\mathcal G_{N,\eta}
&=\mathcal A_Z^*\mathcal A_Z
+\mathcal W^*
\frac{(H_0-E)^2}{(H_0-E)^2+\eta^2}\mathcal W,\\
0<\mathcal G_{N,\eta}
&\le\mathcal G_N,
\qquad \mathcal G_{N,\eta}\uparrow\mathcal G_N
\quad\text{as }\eta\downarrow0.
\end{aligned}}
\tag{35}
$$

Strict positivity at positive $\eta$ also follows directly from $J\Psi_{E+i\eta}n=n$. The convergence is in finite-dimensional operator norm as well as in the increasing quadratic-form sense. It remains valid at every retained threshold; no real-axis $C^1$ assertion enters.

For $d>0$, the error has the explicit spectral-window bound

$$
0\le\mathcal G_N-\mathcal G_{N,\eta}
\le\mathcal W^*\mathbf1_{[E-d,E+d]}(H_0)\mathcal W
+\frac{\eta^2}{d^2}\mathcal W^*\mathcal W.
\tag{36}
$$

There is no claimed convergence rate without control of that reference spectral mass. The value in (34) is nevertheless a monotone lower metric obtainable from a complex-energy conormal calculation. It already includes every closed response and every pole norm; it does not rely on an unproved derivative of a threshold radiation amplitude.

If a real $C^1$ chart is independently justified, (7) gives $P_NA'(E)|_N=-\mathcal G_N$. This does not imply monotonicity of the compression to the moving space $N(E)$. For a differentiable orthonormal frame $U(E)$ of that space, chosen with $U^*U'=0$, let $C=P_{N^\perp}AU$ and $\Gamma=U'$. Then

$$
\frac{d}{dE}(U^*AU)
=-\mathcal G_U+\Gamma^*C+C^*\Gamma.
\tag{37}
$$

Here $\Gamma=-T^\dagger T'U$ when $T$ has locally constant rank. Equation (37) locates the correction in the actual mixing block. At a genuine joint kernel that block vanishes on the vector, recovering the earlier negative physical-Gram derivative. Away from it, the conormal norm identity supplies no automatic sign for the moving compressed matrix.

## Remaining calculation

The actual high-boundary obstruction now has a Hermitian form: $S$ contains the complete real conormal information, its radiation columns are $F$, and all dissipative high-boundary feedback is the explicit nonnegative finite matrix $K$. On the nonradiating subspace, that feedback vanishes exactly. On $\ker A$, it controls the collar correction through (5) and yields (23) once the finite conservative window passes (18).

No value of $f_\delta$, no certified spectrum of $S$, and no high-energy bound for the local reconstruction constants has been supplied. The pure-pole exclusion (29) and physical metric identity (35) are unconditional consequences of the established actual construction. The transmission theorem (23) is a concrete conditional certificate requiring the stated finite data. None of these statements produces an embedded eigenvector or rules out all high positive energies at one rank.

## Batch 031 continuation

The [stationary core spectral response](stationary-core-spectral-response.md) now removes all exact interior-pole coordinates by a constrained reduction that preserves physical reconstruction and radiation. Its residual feedback is $K_{\rm res}=V(I-P_U)V^*\le K$, and the mandatory pole contribution to the conservative and outgoing-real inertia is explicit. The residual conservative matrix and radiation map still require an actual joint-kernel or injectivity calculation.
