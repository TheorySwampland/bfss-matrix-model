# Positive threshold dressed charge

Date: 2026-10-14. Batch: 043. Status: an actual finite-jet charge identity and, using the explicit static calculation in [positive threshold static virial](positive-threshold-static-virial.md), a supersymmetric determination of the remaining charge coefficient. The order-$R^{-3}$ on-shell child threshold compression vanishes. The deduction has not been independently reviewed. The unit [entry](../ENTRY.md) was read in full. No positive-spectrum or threshold-continuation conclusion is asserted.

## Charge identity

Use the physical SU(3) binary slice, its exact positive half-density, and the covariant fast line. Work on a fixed annular center chart with $y=Rx$, $Y=\eta t$, $\eta=R^{-1/2}$. Keep the complete finite child energy window, and perform all charge algebra on the full slow output before restricting to the chosen ordinary sector. An individual physical charge need not preserve that sector.

Fix one normalized real supercharge spinor. In a smooth even trivialization of the covariant fast projection, write its actual charge blocks as

$$
Q_\eta=\begin{pmatrix}A_\eta&B_\eta^*\\ B_\eta&C_\eta\end{pmatrix},
\qquad
\begin{aligned}
A_\eta&=S_\eta+\eta^6a_6+O(\eta^8),\\
B_\eta&=\eta^2\beta+\eta^3\gamma+\eta^4\delta+O(\eta^5),\\
C_\eta&=\eta^{-1}c+T+\eta c_1+O(\eta^2).
\end{aligned}
\tag{1}
$$

Here $S_\eta=S+\eta^2S_{\mathrm{center}}$ is the exact slow charge in the scaled coordinates. Its coefficient $S$ is the complete child charge, and $S^2=H_2$. The operator $T$ is that child charge acting in the complete fast complement. The scalar fast charge $c$ is invertible there, with

$$
c^2=L,\qquad \{c,T\}=0,\qquad g=c^{-1}.
\tag{2}
$$

The finite-jet statement in (1) uses the [retained diagonal estimate](covariant-channel-diagonal-form.md), fast-boson reflection, and the finite Schwartz child-source class. Its coefficients are actual slice jets, including frame and ordering contributions. The $η^2$ center charge contributes to the exact comparison $S_\eta^2$ and to later interaction coefficients; it does not enter the coefficient calculated below.

The first charge graph coefficients solving $C_\eta X-XA_\eta=-B_\eta+XB_\eta^*X$ are

$$
X_3=-g\beta,\qquad
X_4=-g\gamma-g^2(T\beta+\beta S).
\tag{3}
$$

This follows by comparing powers $\eta^2$ and $\eta^3$ and using $gT=-Tg$. No inverse of an unbounded slow charge is used. The complete fast inverse and its energy bounds control the corresponding finite-source remainder, as in the preceding Hamiltonian jet construction.

The two graph coefficients in (3) are common to all sixteen charges. Indeed, let $W_1$ and $W_2$ be the first two off-diagonal jets of the actual Hamiltonian. The charge square gives $W_1=c\beta$ and $W_2=c\gamma+T\beta+\beta S$, so

$$
X_3=-L^{-1}W_1,\qquad X_4=-L^{-1}W_2.
\tag{3a}
$$

Both expressions are independent of the charge spinor. Conversely, substitution of (3a) into each charge graph equation cancels its off-diagonal block through order $\eta^3$. The remaining charge off-diagonal block is $O(\eta^4)$ on the finite source class. Its contribution to the retained charge square starts at $\eta^8$. Thus the same normalized Hamiltonian coefficient at order $\eta^6$ equals $\{S_\alpha,q_{6,\alpha}\}$ for every real unit supercharge spinor. This is an actual simultaneous finite-jet statement; it does not assume that the sixteen covariant frozen fast kernels coincide at noncommuting child tuples.

Normalize the graph by its positive Gram factor. Put

$$
M=\beta^*g^2\beta,
\qquad
\widetilde q_6=a_6-\beta^*g\gamma-\gamma^*g\beta-\beta^*g^2T\beta.
\tag{4}
$$

The resulting normalized retained charge has coefficient

$$
\boxed{q_6=\widetilde q_6-\frac12\{M,S\}.}
\tag{5}
$$

Indeed its order-six correction is $a_6+\frac12(\beta^*X_4+\gamma^*X_3+X_4^*\beta+X_3^*\gamma)$. Substitution of (3) gives (5). This calculation keeps the slow charge in $T$; moving it through $\beta$ without its Clifford contraction would change the coefficient.

Let $C_3(z)$ denote the $R^{-3}=\eta^6$ Hamiltonian Schur coefficient. The actual square $H=Q^2$, interpreted through the closed charge form when necessary, gives

$$
\boxed{
C_3(z)=\{S,\widetilde q_6\}-SMS-zM
=\{S,q_6\}+\frac12\{M,H_2-z\}.
}
\tag{6}
$$

For a direct block verification, the first three Hamiltonian off-diagonal jets are

$$
\begin{aligned}
B_1^{H}&=c\beta,\\
B_2^{H}&=c\gamma+T\beta+\beta S,\\
B_3^{H}&=c\delta+T\gamma+c_1\beta+\gamma S,
\end{aligned}
\tag{7}
$$

while $D_0^H=T^2+\{c,c_1\}$ and $A_6^H=\{S,a_6\}+\gamma^*\gamma+\beta^*\delta+\delta^*\beta$. Insert (7) into the Hamiltonian Schur formula with $G=L^{-1}=g^2$. The terms containing $\delta$ and $c_1$ cancel. The $T^2$ term cancels its counterpart from $(B_2^H)^*G B_2^H$. The remaining terms are exactly the first expression in (6).

The finite child projection belongs only at the external ends of these formulas. In particular $T$ acts on every child state produced by $\beta$, including states outside the retained child energy window. The subsequent high-child Schur minimization contributes only at higher order and does not change (6).

For the complete child threshold projection $\Pi_\tau$, (6) gives the exact coefficient identity

$$
\boxed{\Pi_\tau C_3(\tau)\Pi_\tau
=\Pi_\tau\{S,q_6\}\Pi_\tau.}
\tag{8}
$$

The energy-dependent Gram term therefore disappears on shell. Equation (8) by itself does not make the remaining anticommutator zero. The charge algebra is performed before ordinary compression; one must not replace $S$ by a scalar $\sqrt\tau$ on a fixed ordinary input space. The actual coefficient is determined below by its kinetic and quartic terms together with the simultaneous charge square.

## Clifford contraction

At the scalar center let $d$ be the cross-block root separation in the scaled variable. Let $q$ be a trace-orthonormal slow color and put $I_q=\operatorname{Tr}_{\mathfrak n}(K_q^*K_q)$. Thus $I_q=2$ for each internal color and $I_C=6$ for the center color. The actual fast-linear Yukawa source is $W_1J_0=c\beta$. Its scalar oscillator energy is $2d$.

The scalar fast contraction gives

$$
M=48d^{-3}I.
\tag{9}
$$

The more detailed symmetric slow-Clifford covariance has weight

$$
w_q=\frac{I_q}{2d^3}.
\tag{10}
$$

If $\vartheta_a$ are the slow Clifford generators with $\{\vartheta_a,\vartheta_b\}=\delta_{ab}$ and $N$ is this symmetric covariance matrix, then

$$
\sum_{a,b}N_{ab}\vartheta_a\vartheta_c\vartheta_b
=\sum_bN_{cb}\vartheta_b-\frac12\operatorname{Tr}(N)\vartheta_c.
\tag{11}
$$

The scalar quantity $\frac12\operatorname{Tr}(N)$ is $M$. Since $\beta$ is independent of the child coordinate, the child momenta in $T$ do not differentiate it. The same identity applies to the multiplication coefficients of the child charge. Consequently

$$
\beta^*g^2T\beta+\frac12\{M,S\}=d^{-3}S,
$$

and (5) becomes

$$
\boxed{q_6=a_6-\beta^*g\gamma-\gamma^*g\beta-d^{-3}S.}
\tag{12}
$$

The last numerical coefficient is an internal-color coefficient. The center weight is $3d^{-3}$, but its charge occurs two powers of $\eta$ later in the present annular scaling.

## Child kinetic coefficient

There is an explicit coefficient beyond the energy slope. It can be computed in the fixed spectral-axis slice at the scalar child point $B=0$. The actual [vacuum derivative calculation](binary-vacuum-coefficient.md) gives

$$
\langle\partial_{B_i^q}\Omega,\partial_{B_j^{q'}}\Omega\rangle
=\frac{I_q}{d^2}\delta_{qq'}\delta_{ij}
\tag{13}
$$

for the symmetric quantum metric. Parallel derivatives are two-boson breathing excitations; transverse derivatives are fermion particle-hole excitations. Both have fast energy $2d$. The mixed kinetic source $-i\sum_{i,q}p_i^q\partial_{B_i^q}\Omega$ therefore contributes

$$
-\frac{I_q}{2d^3}|p^q|^2
\tag{14}
$$

to the normalized Hamiltonian kinetic coefficient.

The direct metric term must also be included. At $B=0$ the longitudinal orbital momentum contains

$$
L_A^{\mathrm{orb}}=-\sum_{i\perp e,q,F}f_{AqF}Y_i^Fp_i^q.
\tag{15}
$$

Its actual kinetic coefficient is $1/(2r^2)$. Using $\langle Y_i^FY_j^G\rangle=\delta_{ij}\delta_{FG}/(2r)$ gives the direct contribution $I_q|p^q_\perp|^2/(4r^3)$. The derivative-ordering terms in the full orbital square have lower child differential order and do not change this principal symbol. In the scalar child directions the intrinsic axis has zero child derivative, so the moving-axis differential adds no further child-child principal coefficient. Its possible center-child average vanishes by the orthogonality of the internal and center color traces.

Combining the direct and virtual terms yields

$$
\boxed{
\sigma_2\bigl(\{S,q_6\}\bigr)
=-\frac1{d^3}\sum_{q\in\mathfrak{su}(2)}
\left((p_e^q)^2+\frac12|p_\perp^q|^2\right).
}
\tag{16}
$$

The principal tensor at this order is independent of $B$: each additional $B/r$ in the actual coefficient raises its radial order. Thus the scalar-point calculation determines the complete child second-order principal coefficient of this jet. Equation (16) concerns the symmetric Hamiltonian symbol. By itself it does not determine a possible charge-frame rotation whose anticommutator has zero second-order symbol.

In the fixed-axis charge formula the direct child first-order metric correction $a_6$ is zero at $B=0$: the exact derivative terms are the bare slow charge and the longitudinal $\vartheta_f t p_B$ term. The symmetric Clifford-vector part of (12) therefore has

$$
\sigma_1(q_6)_{\mathrm{sym}}
=-d^{-3}\left(S_{\mathrm{kin},e}+\frac12S_{\mathrm{kin},\perp}\right).
\tag{17}
$$

Equivalently, the longitudinal cross contraction supplies $-(2d^3)^{-1}S_{\mathrm{kin},\perp}$ in $\beta^*g\gamma+\gamma^*g\beta$. Equation (16), rather than an assumption of zero kinetic renormalization, fixes this nonzero symmetric coefficient in the stated coordinates.

## Virial generator

The nonzero principal coefficient is compatible with a coordinate and half-density correction. Put

$$
D_e=\frac12\sum_q(B_e^qp_e^q+p_e^qB_e^q),\qquad
D_\perp=\frac12\sum_{i\perp e,q}(B_i^qp_i^q+p_i^qB_i^q),
$$

and define the skew-adjoint formal generator on the Schwartz child core

$$
\boxed{K=-\frac{i}{d^3}\left(D_e+\frac12D_\perp\right).}
\tag{18}
$$

The normalization follows from $[H_{2,\mathrm{kin}},D_j]=-i\sum_q(p_j^q)^2$, so $[H_{2,\mathrm{kin}},K]$ is exactly (16). Write the child charge as kinetic pieces and commutator pieces,

$$
S=S_{\mathrm{kin},e}+S_{\mathrm{kin},\perp}
+S_{\mathrm{pot},e\perp}+S_{\mathrm{pot},\perp\perp}.
$$

The full candidate commutator is

$$
[S,K]=d^{-3}\left(
-S_{\mathrm{kin},e}-\frac12S_{\mathrm{kin},\perp}
+\frac32S_{\mathrm{pot},e\perp}+S_{\mathrm{pot},\perp\perp}
\right).
\tag{19}
$$

For $q_6=[S,K]$, the commutator contribution in (12) must satisfy

$$
\boxed{
\left(a_6-\beta^*g\gamma-\gamma^*g\beta\right)_{\mathrm{pot}}
=d^{-3}\left(\frac52S_{\mathrm{pot},e\perp}
+2S_{\mathrm{pot},\perp\perp}\right),
}
\tag{20}
$$

Here $\gamma$ contains the actual noncommuting frozen-charge defect and the longitudinal derivative term. The coefficient $a_6$ contains the complete retained commutator, density, and moving-frame jet. Neither is discarded by fast parity. The following structural argument determines their complete combination in (20), without assuming separate cancellations of these summands.

Once (19) holds for the complete jet, $\{S,q_6\}=[H_2,K]$, and the Schwartz child eigenfunction bounds justify

$$
\Pi_\tau[H_2,K]\Pi_\tau=0.
\tag{21}
$$

At the Hamiltonian level the potential and fermion coefficients have an equally explicit expression. If $H_2=T+V_4+V_F$, with $V_{F,e}$ and $V_{F,\perp}$ its linear-coordinate Yukawa pieces, it is

$$
\begin{aligned}
[H_2,K]=d^{-3}\bigg[&-p_e^2-\frac12p_\perp^2
+\frac32\sum_{r\perp e}|[B_e,B_r]|^2\\
&+\sum_{r<s,\ r,s\perp e}|[B_r,B_s]|^2
+V_{F,e}+\frac12V_{F,\perp}\bigg].
\end{aligned}
\tag{22}
$$

## Charge rigidity

The [static virial calculation](positive-threshold-static-virial.md) supplies the complete bosonic quartic coefficient of the normalized effective Hamiltonian:

$$
H_{6,\mathrm{quartic}}=d^{-3}\left(
3V_{4,e\perp}+2V_{4,\perp\perp}\right),
\tag{23}
$$

where $V_{4,e\perp}=\frac12\sum_{i\perp e}|[B_e,B_i]|^2$ and $V_{4,\perp\perp}=\frac12\sum_{i<j,\ i,j\perp e}|[B_i,B_j]|^2$. Thus both its child kinetic coefficient (16) and its quartic coefficient (23) agree with $[H_2,K]$. This is the input used below. No conclusion is drawn from an unevaluated fermion determinant.

### Actual coefficient class

The exact slice charge restricts $q_6$ to a small coefficient class. The leading charge source $\beta$ is independent of $B$ and contains one slow Clifford generator. Its constituents are the derivative of the fast section, the quadratic-fast term, and the orbit-spin and half-density terms. The coefficient $\gamma$ consists of the longitudinal $\vartheta_f t p_B$ term and the noncommuting frozen-charge defect. The latter is homogeneous of degree two in $B$ and vanishes on commuting child tuples. Both parts of $\gamma$ contain no slow Clifford generator. Fast Clifford operators retain their usual slow-parity factor in this statement.

The off-block color Gauss generator has one slow and one fast Clifford factor, because $\operatorname{ad}(\mathfrak n)$ interchanges $\mathfrak k_0$ and $\mathfrak n$. Contracting it with the fast Clifford factor in the longitudinal charge gives one slow Clifford factor. The additional intrinsic slow-row orbit-spin term cannot produce a third-degree slow Clifford term at the order under consideration: physically $C_\ell=O(Y/r)=O(\eta^3)$ and $K_e^{-1}=O(\eta^2)$, so that term starts at $\eta^5$. Its virtual cross with $\beta$ first enters the retained charge at $\eta^8$. Its direct diagonal vanishes by fast fermion parity. The only apparent third-degree slow Clifford expression at order six is $\beta^*g^2T\beta$, and (11) reduces it exactly to one slow Clifford factor.

The direct retained coefficient $a_6$ has only a constant-coefficient child derivative part and a homogeneous quadratic multiplication part. This follows by expanding the actual coefficient dependence on $B/r$: the leading retained remainder is $r^{-1}\mathcal A(c+B/r)$, whose constant and linear child terms vanish by the commuting-locus identity in [the diagonal calculation](covariant-channel-diagonal-form.md). Its first possible contribution here is quadratic in $B$. The Berry contribution has the same degree: at order $\eta^6$ the derivative of a degree-three product of section jets has degree two in $B$. The intrinsic $r^{-3}$ slow metric coefficient is independent of $B$ at its first radial order; differentiation of its next $B/r$ coefficient raises that order. The remaining intrinsic density and frame terms have the larger orders already recorded above. In particular there is no independent constant or linear-$B$ multiplication term at $\eta^6$.

Every homogeneous quadratic map of the child tuple that vanishes on commuting tuples is a linear combination of its rank-one minors. In the SU(2) color representation these are the components of $F_{ij}=[B_i,B_j]$. Color covariance permits only the invariant pairing of this adjoint color with the internal slow Clifford color. A center Clifford factor cannot pair with one adjoint color to give a scalar. Consequently $q_6$ is linear in the internal slow Clifford generators, with terms linear in $p_B$ and terms linear in $F_{ij}$. This establishes the coefficient class from the actual charge, before invoking symmetry to identify its constants.

### Principal coefficient

Put $\mathcal R_\alpha=q_{6,\alpha}-[S_\alpha,K]$. The finite graph is covariant, so its coefficients at fixed $e$ are equivariant under the stabilizer $\operatorname{Spin}(8)$ and the internal SU(2). Choose an orthonormal frame with $e$ as its ninth axis. The commutant of $\operatorname{Spin}(8)$ on the real sixteen-dimensional spinor is spanned by $I$ and $\gamma_e$. Its two vector copies in the endomorphism algebra are spanned by $\gamma_i$ and $\gamma_{ei}=\gamma_e\gamma_i$, for $i\perp e$. Thus the possible derivative coefficient is

$$
\mathcal R_\alpha^{\mathrm{kin}}
=\sum_a\vartheta_\mu^a\left[
p_e^a(a\gamma_e+bI)
+\sum_{i\perp e}p_i^a(c\gamma_i+d_1\gamma_{ei})
\right]_{\mu\alpha}.
\tag{24}
$$

The constants include the common factor $d^{-3}$. Internal color covariance has supplied the unique Kronecker pairing of the derivative and Clifford colors. The kinetic coefficient of the common Hamiltonian residual is zero by (16). For momentum only in the $e$ direction, the bosonic charge cross in (24) is proportional to $aI+b\gamma_e$ on the supercharge-spinor index. For momentum only in one transverse direction it is proportional to $cI-d_1\gamma_e$. Since the identity holds for every real unit spinor, both matrices vanish. Their scalar and $\gamma_e$ parts are independent, so $a=b=c=d_1=0$. There is no remaining invariant charge-frame rotation at this order. Therefore $\mathcal R_\alpha$ is a multiplication operator in the coefficient class just established.

### Commutator coefficient

The two copies of the transverse bivector representation in the spinor endomorphism algebra are spanned by $\gamma_{ij}$ and $\gamma_e\gamma_{ij}$. Together with the two vector copies above, this gives the complete possible multiplication residual

$$
\begin{aligned}
\mathcal R_\alpha={}&
\sum_{a,\ i\perp e}F_{ei}^a\vartheta_\mu^a
(u\gamma_{ei}+v\gamma_i)_{\mu\alpha}\\
&+\sum_{a,\ i<j,\ i,j\perp e}F_{ij}^a\vartheta_\mu^a
(w\gamma_{ij}+x_1\gamma_e\gamma_{ij})_{\mu\alpha}.
\end{aligned}
\tag{25}
$$

No higher Clifford power or additional spatial tensor is allowed by the actual coefficient class. The matrices in (25) span all equivariant maps, rather than only the structures already present in the bare charge.

Choose a child tuple with only $B_e$ and one $B_i$ nonzero, in noncommuting internal colors. There is then one nonzero bracket $F_{ei}$. The bosonic degree-four part of $\{S_\alpha,\mathcal R_\alpha\}$ is a nonzero common normalization times $|F_{ei}|^2$ and the symmetric spinor matrix

$$
uI-v\gamma_e.
\tag{26}
$$

For example, this follows from $(\gamma_{ei})^t=-\gamma_{ei}$, $\gamma_i^t=\gamma_i$, and $\gamma_{ei}\gamma_i=\gamma_e$. Its sign convention is unchanged if the common potential-charge normalization is absorbed into $u,v$. The quartic Hamiltonian residual is zero by (23). Hence (26) vanishes for every supercharge spinor, and $u=v=0$.

Next choose only two transverse child components $B_i,B_j$ nonzero and noncommuting. The same calculation gives the symmetric matrix

$$
wI+x_1\gamma_e.
\tag{27}
$$

Again (23) makes this zero, so $w=x_1=0$. These tests compare polynomial coefficients of the actual physical charge identity. A residual Gauss term contains momentum or fermions and cannot change its bosonic quartic multiplication coefficient. No inverse or projection onto a neighboring ordinary sector is needed.

Thus $\mathcal R_\alpha=0$ for every spinor. In particular the complete identities are

$$
\boxed{
q_{6,\alpha}=[S_\alpha,K],\qquad
H_{6,\mathrm{norm}}=[H_2,K].
}
\tag{28}
$$

The Yukawa coefficient in (22) follows from the exact charge square in (28). The rigidity argument supplies it after the kinetic and quartic calculations; it does not assert that a bosonic trace alone computes a fermion coefficient. Equation (20) is now a determined combination of the actual remaining charge contractions.

## On-shell compression

Combining (6), (9), and (28) gives the complete leading Schur coefficient in the specified annular coordinate and normalized band convention:

$$
\boxed{
C_3(z)=[H_2,K]+48d^{-3}(H_2-z).
}
\tag{29}
$$

The factor $d$ depends only on the fixed scaled outer variable and commutes with the child operator. For the complete finite child threshold eigenspace, its Schwartz regularity puts $K\Pi_\tau$ in the needed child operator domains. Therefore

$$
\boxed{\Pi_\tau C_3(\tau)\Pi_\tau=0.}
\tag{30}
$$

The nonzero energy slope $\partial_zC_3=-48d^{-3}I$ is consistent with (30); it is the physical reconstruction metric, while the remaining energy-independent term is the explicit child coordinate commutator. The complete finite-window and high-child reductions remain those of the preceding finite-jet construction. The result concerns the first annular inverse-radius interaction coefficient with scaled center derivatives. It is not a uniform expansion at arbitrary physical outer momentum, an all-order radial cancellation, or a meromorphic continuation theorem for the full threshold resolvent.
