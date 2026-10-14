# Stationary contact Poisson map

Date: 2026-10-14. Batch: 041. Status: a finite-order local fixed-energy Poisson construction for the actual physical Hamiltonian, with the complete contact cluster, positive flux normalization, physical conormal trace, and the original endpoint convention. The direct angular contact coefficient is also determined. An exact global outgoing solution and a complete stationary radiation estimate are not asserted. The unit [ENTRY](../ENTRY.md) was reread in full.

The [contact flowbox](stationary-contact-flowbox.md) specifies compatible transverse data and keeps the actual scalar shape Hamiltonian. The construction below supplies their longitudinal equation and physical Cauchy pair. It uses the finite-source reconstruction of [higher-pair local comparison](higher-pair-local-comparison.md#interior-reconstruction) and the original-source comparison in [complete contact observation](complete-contact-higher-pair-observation.md#unchanged-physical-preparation). All internal Clifford factors remain present.

## Physical statement

Write $\mathbb H_h=H_3/L$, $h=L^{-3/2}$, and fix a compact regular Cartesian neighborhood of the collinear contact. The retained projection $P_c$ contains the double-short occupation, both triangle orientations, the exceptional occupations $(4,0,0),(0,4,0)$, and the two-quantum long pair before the exact ordinary-type and physical-sign projection. Every decoration is included. This complete cluster is separated from its remaining fast fiber spectrum on a sufficiently small fixed neighborhood. No gap between two members of $P_c$ is inverted.

Choose an incoming hypersurface transverse to positive normal motion and a compact tangential phase neighborhood on which every retained normal velocity has the same strictly positive lower bound. The admissible energy interval and phase neighborhood can be made smaller to arrange this condition. A fixed energy outside that common propagating window is not covered by the positive-root construction for the whole cluster.

There are a Hermitian finite-matrix operator $B_{c,2}$ and a properly supported physical reconstruction $J_{c,2}$, with canonical symbols

$$
j_{c,2}=i_c+h j_1+h^2j_2,
\qquad b_{c,2}=b_0+h b_1+h^2b_2,
\tag{1}
$$

such that, with nested interior cutoffs,

$$
\begin{aligned}
\|\chi_{\mathrm{mid}}[(\mathbb H_h-E)J_{c,2}
 -J_{c,2}(B_{c,2}-E)]f\|
 &\le Ch^3\|f\|_{\mathcal G},\\
\|(J_{c,2}^*J_{c,2}-I)f\|
 &\le Ch^3\|f\|_{\mathcal G}.
\end{aligned}
\tag{2}
$$

Here $\mathcal G$ is a fixed finite collection of semiclassical slow derivative norms and fast polynomial moments, chosen once for the order-two Taylor and Weyl remainder. Compact tangential phase localization and the first-order propagation below give bounded such norms on a fixed sufficiently short slab. The finite oscillator input has bounded fast moments of every fixed order.

The retained operator has a local positive Poisson map $K_E^+$, determined by arbitrary compatible tangential data $a$, with

$$
(B_{c,2}-E)K_E^+a=O_{\mathcal G}(h^\infty)
\quad\text{in the smaller slab}.
\tag{3}
$$

The full symbol of the chosen Hermitian realization of $B_{c,2}$ is used in (3). Constructing (3) to all orders does not extend the actual physical reconstruction (1) beyond order two. The physical map

$$
\mathcal P_{E,2}^+a=\zeta J_{c,2}K_E^+a
\tag{4}
$$

therefore satisfies the actual operator statement

$$
\boxed{
\chi_{\mathrm{mid}}(\mathbb H_h-E)\mathcal P_{E,2}^+a
=O(h^3)\|a\|_{\mathcal G_\perp}.}
\tag{5}
$$

The outer cutoff $\zeta$ is one on the smaller slab. Its differentiated source is retained outside that slab. The construction uses an actual compact fast realization, so (4), for localized smooth data, lies in $D(\mathbb H_h)$. This is not a formal action of the Hamiltonian on an oscillator series. It is a finite-order actual Poisson jet; (5) alone does not make (4) an exact stationary state.

The physical boundary reference is the ordered pair

$$
\boxed{
\left(\gamma_0\mathcal P_{E,2}^+a,
\frac{h^2}{2}\nabla_n\mathcal P_{E,2}^+a\right).}
\tag{6}
$$

The second row includes derivatives of $J_{c,2}$ and the complete density, gauge, and moving-frame transformation. Its definition by the actual Green formula also covers a non-Euclidean coordinate expression. Replacing this row by a scalar multiple of the first row would lose the subprincipal endpoint correction.

## Scalar shape operator

In the affine section convention $q=s\omega+y$, the complete principal scalar operator contains

$$
H_j^0=
\frac12\left[p_R^2+p_C^2+|p_q|^2+
R^{-2}|Cp_q-qp_C|^2\right]+V_j(R,C,|q|).
\tag{7}
$$

The order-$h$ axis connection, the compensated angular action, the density term, and the finite angular squares remain at their proper orders. In particular, the normal coefficient at $q=0$ is $1+C^2/R^2$, not one for an arbitrary fixed-width $C$ profile. The scalar force in $R$ remains in (7) and in every characteristic flow.

For the root calculation one may use Gaussian normal coordinates for the full smooth slow metric, with the corresponding density unitary. In those coordinates the principal normal symbol has the form

$$
p_0(s,y,\sigma,\eta)=\frac12\sigma^2 I+K_0(s,y,\eta)-E,
\qquad
r=[2(E-K_0)]^{1/2}\ge\nu_0 I.
\tag{8}
$$

The variable $y$ here includes all remaining slow coordinates. The finite matrix $K_0$ contains their complete kinetic energy and each retained fast occupation potential. Equation (8) is a coordinate form of (7), not a flat-shape replacement. Returning to the original affine section restores its actual normal velocity and conormal coefficient. At the symmetric contact point the two normal conventions agree to leading order.

The principal matrix is occupation diagonal in the smooth oscillator frame. Its entries may cross. Positive functional calculus in (8) does not require smooth individual eigenvectors at those crossings.

## Positive factorization

Use $D_s=-i\partial_s$ and the tangential Weyl convention

$$
a\#b=ab+\frac{ih}{2}\{a,b\}_\perp+O(h^2),
\quad
\{a,b\}_\perp=
\sum_\ell(\partial_{y_\ell}a\,\partial_{\eta_\ell}b
-\partial_{\eta_\ell}a\,\partial_{y_\ell}b).
\tag{9}
$$

The symbol of $B_{c,2}-E$ need not be quadratic in normal momentum beyond principal order: the reconstruction can produce higher normal powers. Use its full symbol in the right factorization

$$
p=E_+\#(\sigma-A_+)+O(h^N),
\qquad
(E_+)_0=\tfrac12(\sigma+r),
\qquad (A_+)_0=r.
\tag{10}
$$

The left factor is elliptic near the positive shell. At each order, right division of the defect by $\sigma-r$ determines the next tangential symbol of $A_+$. The matrix equation has the form

$$
rX+Xr=F,
\qquad
X=\int_0^\infty e^{-tr}F e^{-tr}\,dt,
\qquad \|X\|\le\frac{\|F\|}{2\nu_0}.
\tag{11}
$$

For a polynomial $f(\sigma)$, its right evaluation is $f^R(r)=\sum_m f_mr^m$. Smooth normal symbols have the corresponding functional-calculus right evaluation; it remains smooth across eigenvalue crossings. In a basis diagonalizing $r$ at one point, (11) divides an entry by $r_a+r_b$. No denominator $r_a-r_b$ appears.

For clarity, write $p=p_0+hp_1+O(h^2)$ and $p_1=\sum_m a_m\sigma^m$. If $A_+=r+h a_1+O(h^2)$, direct right substitution gives

$$
\boxed{
ra_1+a_1r
=i\partial_s r-\frac i2\{r,r\}_\perp-2p_1^R(r).}
\tag{12}
$$

Normal Weyl ordering of $hp_1$ enters the next order. The right evaluation in (12) must not be replaced by an unordered matrix substitution.

Borel summation of this recursion and proper localization give a first-order equation

$$
hD_su=A_+^wu
\tag{13}
$$

whose solutions satisfy (3). This is a tangential pseudodifferential evolution. It is not an ordinary differential equation obtained by freezing transverse variables. The common compact phase neighborhood can be chosen to contain the short characteristic segments of every retained branch, including paths that switch branches. Uniform local graph estimates follow from the usual semiclassical commutator estimate and the finite number of smooth principal branches.

## Flux normalization

The positive characteristic branch has a positive Hermitian Green flux. Through first order its tangential metric is

$$
\mathfrak F_h=
\frac12(A_+^w+(A_+^w)^*)
+h\left[\sum_{m\ge1}\sum_{k=0}^{m-1}
r^k a_m r^{m-1-k}\right]^w+O(h^2).
\tag{14}
$$

The second term is needed when $p_1$ depends on normal momentum. Its scalar value is $h\partial_\sigma p_1(r)$. The complete Green formula determines the higher-order metric. Put $F_h=\mathfrak F_h^{1/2}$ using the positive operator, rather than pointwise-symbol, square root. For $v=F_hu$, (13) becomes

$$
hD_sv=C_Ev,
\qquad
C_E=F_hA_+^wF_h^{-1}-ih(\partial_sF_h)F_h^{-1}.
\tag{15}
$$

The Green identity makes $C_E$ Hermitian modulo the chosen factorization remainder. One may replace it by its Hermitian part within that remainder. A Hermitian extension outside the working phase neighborhood has an exactly unitary tangential propagator $U_E(s,s_0)$. Thus

$$
K_E^+(s)a=F_h(s)^{-1}U_E(s,s_0)a,
\qquad
\text{positive flux}=\|a\|^2
\tag{16}
$$

microlocally to the stated order. The pullback of the physical Green flux by (4) has the same finite jets; a finite positive Gram normalization and its inverse change of input fix the physical convention through order two. This normalization is not a free retained unitary gauge.

For an actually normal-quadratic expression, there is also a direct two-row calculation. Write $D=hD_s$ and

$$
P-E=\tfrac12Da_hD+\tfrac12(Db_h+b_hD)+c_h-E,
\qquad W=a_hDu+b_hu.
\tag{17}
$$

Then the exact Cauchy system is

$$
D\binom{u}{W}=
\begin{pmatrix}
-a_h^{-1}b_h&a_h^{-1}\\
2(E-c_h)+b_ha_h^{-1}b_h&-b_ha_h^{-1}
\end{pmatrix}\binom{u}{W}.
\tag{18}
$$

This matrix is self-adjoint for $J=\tfrac12\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)$; its flux is $\operatorname{Re}\langle u,W\rangle$. Formula (18) applies to an actual quadratic pencil or to a prepared one with all preparation maps restored. It is not an assumption that the unreduced symbol of $B_{c,2}$ remains normally quadratic at order $h^2$.

At a scalar contact $r=\nu I$, the occupation-diagonal principal symbol has $\{r,r\}_\perp=0$. The imaginary derivative $i r_s/(2\nu)$ in the raw root is canceled by the normalization derivative in (15). Hence

$$
\boxed{C_E=\nu I-\frac h\nu p_1(\nu)+O(h^2).}
\tag{19}
$$

For $a_h=I+h\alpha$, $b_h=h\beta$, $c_h=K_0+h\gamma$, the normal flux metric at that point is

$$
\mathfrak F_h=
\nu I+h\left(\frac\nu2\alpha-\frac\gamma\nu\right)+O(h^2).
\tag{20}
$$

The $\beta$ terms cancel in (20), but $p_1(\nu)=\alpha\nu^2/2+\beta\nu+\gamma$ remains in (19). In the symmetric contact frame, the accepted normal Berry compression and affine Cartan kinetic identities give $\alpha=\beta=0$ for the internal first coefficient, and $\gamma=Y$, the full contact matrix. Thus

$$
C_E=\nu I-hY/\nu+O(h^2),
\qquad
F_h^{-1}=\nu^{-1/2}\left(I+\frac{hY}{2\nu^2}\right)+O(h^2).
\tag{21}
$$

Away from that phase point one must retain (7), (12), and (14). The scalar force does not disappear from the root or its transverse evolution.

## Endpoint convention

The original time-slice preparation is

$$
\Psi_h^{\mathrm{orig}}=
\mathcal J_2U_{\mathrm{nf}}T_\rho D_h(-\rho,0)\Psi_h,
\qquad
\mathcal J_2=\chi(H)W\phi(B_{\mathrm{eff}}).
\tag{22}
$$

Its actual source comparison proves

$$
(\mathcal J_2U_{\mathrm{nf}}-J_{c,2})f=O(h^3)
\tag{23}
$$

in norm and the stated energy graph on the original localized source class. It preserves the first two physical reconstruction jets. Formula (23) does not turn the unchanged longitudinal wavepacket into a fixed-energy solution. The stationary family instead uses (16), followed by the same physical source identification through the required order. A longitudinal energy envelope must be transformed along with that identification, as explained in [energy-envelope cancellation](energy-envelope-contact-cancellation.md).

Every change of coefficient acts on both Cauchy rows. For example, if $u=Gv$ for a tangential operator $G(s)$ and the reference quadratic pencil has conormal $W_d=a_dDv+b_dv$, the physical pair is

$$
\binom{u}{W}=
\begin{pmatrix}
G&0\\
a_h[D,G]+b_hG-a_hGa_d^{-1}b_d&a_hGa_d^{-1}
\end{pmatrix}
\binom{v}{W_d}.
\tag{24}
$$

For $a_h=a_d=I$, $b_h=b_d=0$, the lower-left entry is $-ih\partial_sG$. If an original reconstruction depends on normal momentum, first perform its on-shell right reduction; alternatively, compute the two rows directly from (6). Merely replacing its normal symbol by a scalar root in the first row is insufficient.

The original shrinking endpoint rotation is compatible with the positive graph to the required precision. Let $G=\exp(hS_\rho)$, with

$$
(S_\rho)_{jk}=-\frac{C_{jk}}{V_j-V_k}.
\tag{25}
$$

For the first off-diagonal root coefficient,

$$
(a_1)_{jk}=-\frac{2C_{jk}}{r_j+r_k},
\qquad
[r,S_\rho]_{jk}=+\frac{2C_{jk}}{r_j+r_k}.
\tag{26}
$$

Thus the order-$h$ positive-graph defect cancels. On the existing annular weighted family, $S_\rho=O(\rho^{-1})$ and its differentiated terms are $O(\rho^{-2})$. Including the conormal derivative in (24), the remaining graph mismatch is

$$
O(h^2\rho^{-2}).
\tag{27}
$$

At $\rho=h^{5/16}$ this is $O(h^{11/8})=o(h^{4/3})$. This argument retains the reference diagonal root and flux corrections; using a bare scalar reference or dropping the lower Cauchy row would not give (26)--(27). The bound concerns the stated weighted family, not arbitrary singularly localized tangential data.

## Angular principal coefficient

There is a direct fixed-energy check of the leading angular derivative which avoids assigning a radial energy-envelope derivative to transverse data. Let $L_q=\sum_iq_iL_i$, let $T(\omega)$ be a smooth finite angular coefficient with

$$
L_\omega T(\omega)=0,
\qquad
A(\omega)=\sum_iL_i\nabla_{S,i}T(\omega),
\tag{28}
$$

and set

$$
\mathcal H_\nu[T](q)=
\int_{S^{d-1}}e^{i\nu q\cdot\omega/h}T(\omega)\,d\omega.
\tag{29}
$$

Tangential sphere integration by parts gives the exact Cartesian identity

$$
\boxed{
L_q\mathcal H_\nu[T]
=\frac{ih}{\nu}\mathcal H_\nu[A].}
\tag{30}
$$

Indeed, the tangential gradient of the phase supplies $q-(q\cdot\omega)\omega$; the omitted radial part annihilates $T$. The divergence correction is $-(d-1)L_\omega T$ and also vanishes. Formula (30) includes both sides of the focus.

The outgoing radial version has the same sign. After flattening the radial measure, a positive phase $e^{i\nu r/h}$ has the first correction

$$
T-\frac{ih}{2\nu r}
\left(\Delta_S-\frac{(d-1)(d-3)}4\right)T.
\tag{31}
$$

Since $L_n\Delta_ST=-2A$, multiplication by $rL_n$ gives $+ihA/\nu$. The incoming phase has the opposite WKB correction and the reversed spatial direction; its matched contribution is again $+ihA/\nu$. Keeping only the outgoing radial half-line would give the wrong cubic moment.

Suppose the scalar gap along the symmetric contact ray is $V_D-V_T=\alpha r^2+O(r^4)$, with $r=\nu t$ and $\kappa=\alpha\nu^2>0$. The positive-flux Born factor is $-i\sqrt\chi\,dr/\nu$. Equations (30)--(31) then give the direct angular contribution

$$
\frac{h\sqrt\chi}{\nu}
\int_{\mathbb R}e^{i\kappa t^3/(3h)}\,dt\,A
=\boxed{
c_0\sqrt\chi\,\kappa^{-1/3}h^{4/3}\frac A\nu},
\qquad
c_0=\int_{\mathbb R}e^{iu^3/3}\,du.
\tag{32}
$$

The coefficient has positive sign and angular factor one. The first root and flux transformations in (19)--(21) are matrix value operations at the central phase point; they cannot change this angular differential principal coefficient. The full internal source and target transports equal the identity at contact, so their conjugation of (30) changes only its higher powers of $t$. Their separate ray expansion can nevertheless contribute other value terms at order $h^{4/3}$.

For fixed finite angular data, the next radial WKB remainder after multiplication by $rL_n$ is $O(h^2/r)$ and integrates to $O(h^2|\log h|)$ outside the quantum-scale focus. One may cut at $r=h^b$, $1/3<b<1$: the omitted leading angular integral is $O(h^{1+b})=o(h^{4/3})$. Finite partial-wave Bessel bounds control the remaining $r\lesssim h$ region by $O(h^2)$. These facts check the scalar angular matching in (32); a complete BFSS passage estimate must also bound the other matrix and shape terms.

In particular, the axis connection vanishes on the central symmetric ray where $C=p_C=0$, and its angular squares preserve occupation. A contribution from those squares to a different occupation requires an additional transition edge. A direct canonical order-$h^2$ off-occupation term, a varying dark frame along the actual scalar flow, and the finite internal ray transport must still be classified before declaring (32) to be the entire selected coefficient. A projection onto a right stabilizer type absent from every such value map can isolate an angular component, but that representation-theoretic exclusion is an additional input.

## Central Cartan selection

There is a finite central-symbol exclusion useful for the invariant detector in [the Clifford angular calculation](stationary-contact-clifford-angular-symbol.md#invariant-detector). At $q=0$, $C=p_C=p_R=0$, every first-order off-occupation contact coefficient vanishes, and $p_1$ is the occupation-diagonal full Yukawa matrix $Y$. Therefore

$$
(p_1^2)_{DT}=0.
\tag{33}
$$

The new second-order root and flux expressions are built from the canonical $p_2$, quadratic products of $p_1$, and one derivative of $p_1$ paired with a principal scalar coefficient. Equation (33) removes the first possible two-Cartan product. The differentiated off-occupation vertex is Cartan-free; a differentiated Yukawa coefficient has one Cartan generator. The axis connection can contain Cartan rotation generators, but it is occupation diagonal, vanishes at the central phase point, and has no off-occupation first derivative. Thus these root and flux operations create no additional two-Cartan $D\leftarrow T$ value term at that point.

The same exclusion holds for the canonical $p_2$ by the actual fast-parity count. The triangle has three fast quanta and $D$ has four. An operator joining them must have odd total fast degree. A two-Cartan direct term comes from two Cartan-root spin factors and has even fast degree; a virtual two-Cartan term comes from two Cartan-root Yukawa factors and also has even fast degree. Both are excluded. Pairing one such factor with a three-root term permits odd fast degree but leaves only one Cartan generator. The scalar metric, density, ordering, and finite angular squares either have even fast degree or preserve occupation. This is the parity argument of [the complete dark coefficient](complete-dark-contact-coefficient.md#coefficient-support), applied to the other odd-difference occupation pair; it is not a claim that every $p_2$ entry vanishes.

The adapted splitting map $J(R,C)$ acts on fast factors and as the identity on the Cartan module. Its scalar-flow variation therefore keeps the source Cartan type $(4,0,0)$. Such a term has zero projection onto the detector's Cartan $(3,0,0)$ component. One-Cartan terms are odd in Cartan parity and are also excluded from that even target. These observations leave, in the selected central symbol, the quadratic internal ray value

$$
Q=Y_D L_{D,\omega}Y_TJ_\omega
-\tfrac12L_{D,\omega}Y_T^2J_\omega
\tag{34}
$$

and the angular term (32), with the relative bracket $A+Q/\alpha$. The separate Clifford calculation proves that its Cartan $(3,0,0)$ compression has Gram $4\lambda I$ on the indicated source stabilizer type. This proves the central finite-symbol noncancellation. It does not supply a uniform little-$o(h^{4/3})$ estimate for the complete stationary passage.

## Scope

The transverse datum in (16) is free on a noncharacteristic local section, subject to the exact physical equivariance. A fixed ordinary type is implemented by the equivariant angular family and its smooth Cartesian lift. It does not allow an independent macroscopic transverse impact parameter: in a fixed finite band the slow angular momentum is $O(h)$. The angular dependence in (28) must therefore be retained through the focus.

The retained one-way equation has the explicit source estimate

$$
\|v(s)\|\le\|v(s_0)\|+
\frac1h\int_{s_0}^s\|f(\sigma)\|\,d\sigma
\quad\text{for }(hD_s-C_E)v=f.
\tag{35}
$$

Thus an order-$h^3$ retained equation defect changes its local normalized amplitude by $O(h^2)$ on a fixed slab. Formula (35) is not a right-inverse estimate for the full physical stationary problem. After enlarging the finite fast cluster, the actual high-fast Dirichlet complement can be eliminated using its coercive inverse. The exact resulting Schur correction is nonlocal in $s$. Its established finite-order local pseudodifferential comparison, and the finite-source homological construction, do not provide an exact one-way Schur inverse with a uniform physical conormal remainder. That is the missing local correction estimate; the issue is not the absence of every complementary inverse. No global resolvent is available from this argument.

The physical statement proved here is (5). Two further steps remain separate: a complete stationary passage estimate with remainder $o(h^{4/3})$ for the selected physical family, including all shape and endpoint terms; and, if an exact stationary state is required, a justified local correction of (5). Identifying the resulting Cauchy pair with an actual outgoing exterior Poisson map is an additional global matching problem. The [flux-source identity](stationary-contact-flux-source.md) also explains why an arbitrary compact cutoff of a local stationary germ does not itself produce nonzero outgoing radiation.

The scalar precedent for a local microlocal kernel and positive quantum-flux normalization is Sjöstrand--Zworski, [*Quantum Monodromy revisited*](https://math.berkeley.edu/~zworski/qmr.pdf), equations (1)--(4), and [*Quantum Monodromy and Semi-Classical Trace Formulae*](https://www.esi.ac.at/preprints/esi1067.pdf), Section 4. The matrix root, finite physical reconstruction, and endpoint formulas above are derived here; the scalar references are not used as a substitute for those steps.
