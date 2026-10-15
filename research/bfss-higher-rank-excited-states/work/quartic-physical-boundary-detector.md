# Quartic physical boundary detector

Date: 2026-10-16. Batch: 046. Status: every constructed outgoing or incoming normal tail defines a boundary response that is recovered from actual compact BFSS source entries, with an explicit $O(R^{-1/2})$ normal-radius error after the fixed-radius physical limit. Outgoing and incoming tails give mutually orthogonal finite boundary frames. A nonzero detector forces a quantitative normal-annulus response. A sharp radial cutoff bound explains why direct graph truncation cannot supply the same boundary information. No normal extension or physical reflection law is selected. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the complete [maximal-domain escape construction](quartic-escape-maximal-domain.md), its [equivariant tube section](quartic-escape-equivariant-tube.md), the [sector-preserving conjugation](quartic-domain-conjugation-and-escape.md), the [actual generalized-resolvent limit](compact-core-spectral-limit.md), and its application to the complete inherited domain in [compact source defect](quartic-compact-source-defect.md). The calculation retains all 45 normal coordinates, the complete linear Clifford matrix, ordinary type $(10,10,10,0)$, canonical-conjugation sign minus, and either fixed half-return character.

## Boundary functional

Let $S$ be the minimal closure of the complete normal expression $K$ on its inherited compact smooth domain $\mathcal D$. Inner products are conjugate-linear in their first entry. For $u,w\in D(S^*)$ write

$$
\mathcal B(u,w)=\langle u,S^*w\rangle-\langle S^*u,w\rangle.
\tag{1}
$$

Fix one of the actual outgoing tails $u=u_v$ from the maximal-domain construction. Its forced logarithmic-time transport and exact tube half-density give

$$
\|\mathbf1_{r>R}u\|\le C_uR^{-1/2},\qquad
\|\mathbf1_{r>R}Ku\|\le C_KR^{-1/2},\qquad
\mathcal B(u,u)=-\frac{i}{\sqrt{21}}\|v\|^2.
\tag{2}
$$

Here $r$ is the radius of the perpendicular minimum cone; the tail already has invariant tube and lower-radius cutoffs and compact support in the seven unscaled $c$ variables. In particular $u$ and $Ku$ are concrete full-dimensional smooth functions. Outgoing refers to this normal flux sign and imposes no BFSS exterior radiation condition.

Choose a real smooth $\zeta$, equal to one on $(-\infty,1]$ and zero on $[2,\infty)$, and put $\chi_R=\zeta(r/R)$ on the tube. Set

$$
a_R=\chi_Ru,\qquad k_R=\chi_RKu,\qquad
c_R=[K,\chi_R]u.
\tag{3}
$$

All three are elements of $\mathcal D$; $c_R$ is supported in the normal annulus $R\le r\le2R$. Crucially, $k_R$ is the cutoff of $Ku$, whereas $Ka_R=k_R+c_R$.

For every $w\in D(S^*)$, compact-domain Green symmetry gives the exact weak identity

$$
\boxed{
\mathcal B_R(u,w):=
\langle a_R,S^*w\rangle-\langle k_R,w\rangle
=\langle c_R,w\rangle.
}
\tag{4}
$$

The two tail bounds in (2) imply

$$
\boxed{
|\mathcal B(u,w)-\mathcal B_R(u,w)|
\le R^{-1/2}\bigl(C_u\|S^*w\|+C_K\|w\|\bigr).
}
\tag{5}
$$

This is a boundary extraction formula in the maximal graph norm. It does not require a pointwise trace or an elliptic local-domain theorem for the indefinite normal operator. The only integration by parts uses the compact smooth test $a_R$.

## Actual source response

Fix one actual subsequential generalized resolvent $\mathcal G(z)$ of the complete inherited minimum, obtained from the compact BFSS transfer. For $z=x+i\eta$, $\eta>0$, it obeys

$$
\|\mathcal G(z)\|\le\eta^{-1},\qquad
(S^*-z)\mathcal G(z)=I.
\tag{6}
$$

For $f\in\mathscr H$ define $w=\mathcal G(z)f$ and the boundary response

$$
\beta_u(z;f)=\mathcal B(u,\mathcal G(z)f).
$$

Substitution of (6) into (1) gives

$$
\boxed{
\beta_u(z;f)
=\langle u,f\rangle
-\langle (K-\overline z)u,\mathcal G(z)f\rangle.
}
\tag{7}
$$

The conjugate on $z$ belongs in the first-slot source. Define the compact source

$$
b_R(z)=\chi_R(K-\overline z)u=k_R-\overline z a_R
$$

and its finite-radius response

$$
\boxed{
\beta_{u,R}(z;f)
=\langle a_R,f\rangle
-\langle b_R(z),\mathcal G(z)f\rangle
=\langle c_R,\mathcal G(z)f\rangle.
}
\tag{8}
$$

The error is quantitative and uniform over every actual subsequential generalized resolvent:

$$
\boxed{
|\beta_u(z;f)-\beta_{u,R}(z;f)|
\le D_u(z)R^{-1/2}\|f\|,
\qquad
D_u(z)=C_u+\frac{C_K+|z|C_u}{\eta}.
}
\tag{9}
$$

It is locally uniform for $z$ in the upper half-plane. Both source norms on the first line of (8) are bounded independently of $R$:

$$
\|a_R\|\le\|u\|,\qquad
\|b_R(z)\|\le\|(K-\overline z)u\|.
\tag{10}
$$

Thus the extraction uses bounded compact inputs. Computing the large commutator as a standalone source is optional.

## Physical compact entry

Put $T_h=h^{-4/3}P_h-h^{-4/3}$, which is the original BFSS Hamiltonian after the accepted unitary scaling and energy centering. Use the linear, unnormalized corrected compact transfer $I_h$. On each fixed finite family in $\mathcal D$,

$$
\langle I_h p,I_hq\rangle\longrightarrow\langle p,q\rangle,
\qquad
\|T_hI_hp-I_hKp\|\longrightarrow0.
\tag{11}
$$

For a fixed compact source $f\in\mathcal D$, define actual physical quantities

$$
W_h(z;f)=(T_h-z)^{-1}I_hf,
$$

$$
\boxed{
\beta_{h,R}(z;f)
=\langle I_ha_R,I_hf\rangle
-\langle I_hb_R(z),W_h(z;f)\rangle.
}
\tag{12}
$$

This uses one compact-source Gram entry and one compact-source physical resolvent entry. The sources are fixed before taking $h\to0$ and contain the full fermion fiber. Along the subsequence defining $\mathcal G$,

$$
\beta_{h,R}(z;f)\longrightarrow\beta_{u,R}(z;f)
\quad\text{for each fixed }R.
$$

Consequently

$$
\boxed{
\beta_u(z;f)
=\lim_{R\to\infty}\lim_{h\to0}\beta_{h,R}(z;f),
\qquad
\left|\beta_u(z;f)-\lim_{h\to0}\beta_{h,R}(z;f)\right|
\le D_u(z)R^{-1/2}\|f\|.
}
\tag{13}
$$

There is also an exact physical commutator interpretation. Self-adjointness of $T_h$ gives

$$
\beta_{h,R}(z;f)
=\left\langle
(T_h-\overline z)I_ha_R-I_hb_R(z),W_h(z;f)
\right\rangle.
$$

Using $Ka_R=b_R(z)+\overline z a_R+c_R$, one obtains

$$
\left|\beta_{h,R}(z;f)
-\langle I_hc_R,W_h(z;f)\rangle\right|
\le\frac{\|I_hf\|}{\eta}
\|T_hI_ha_R-I_hKa_R\|.
\tag{14}
$$

The right side tends to zero for fixed $R$ by the established transfer. Formula (14) identifies the physical observable that tends to the normal annular pairing, while (12) supplies its expression with uniformly bounded normal inputs. No extension of $I_h$ to the noncompact maximal-domain tail is assumed.

## Incoming and outgoing frame

Choose any finite orthonormal family of initial sections $v_1,\ldots,v_N$ in the exact forced transport. Let $u_j$ be their outgoing tails and let $\Theta$ be the established sector-preserving antiunitary. Set

$$
U_j^{\mathrm{out}}=21^{1/4}u_j,
\qquad
U_j^{\mathrm{in}}=\Theta U_j^{\mathrm{out}}.
$$

The outgoing pairing and conjugation give

$$
\mathcal B(U_j^{\mathrm{out}},U_k^{\mathrm{out}})=-i\delta_{jk},
\qquad
\mathcal B(U_j^{\mathrm{in}},U_k^{\mathrm{in}})=i\delta_{jk}.
\tag{15}
$$

The cross pairing vanishes:

$$
\boxed{\mathcal B(U_j^{\mathrm{out}},U_k^{\mathrm{in}})=0.}
\tag{16}
$$

To see this, normal inversion under $\Theta$ preserves $r$, while anti-linearity changes $e^{i\varphi(r)}$ to $e^{-i\varphi(r)}$. In the upper radial Green form, the two leading derivatives of the opposite phases cancel exactly. The common slice norm is $O(r^{-2})$ and the remaining transport and dilation derivatives are $O(r^{-1})$ relative to the amplitude, giving $O(r^{-3})$ for the boundary pairing. Tube-cutoff errors decrease faster than any power. The volume pairings converge because both tails and their $K$ images are in $L^2$, so their limit is zero. This argument retains their full matrix transport and does not assume that opposite-frequency transverse profiles are pointwise orthogonal.

For any $w\in D(S^*)$, define

$$
A_j^{\mathrm{out}}(w)=i\mathcal B(U_j^{\mathrm{out}},w),
\qquad
A_j^{\mathrm{in}}(w)=-i\mathcal B(U_j^{\mathrm{in}},w).
\tag{17}
$$

Equations (15)–(16) imply the exact finite decomposition

$$
w=\sum_{j=1}^N A_j^{\mathrm{out}}(w)U_j^{\mathrm{out}}
+\sum_{j=1}^N A_j^{\mathrm{in}}(w)U_j^{\mathrm{in}}+w_\perp,
$$

where $\mathcal B(U_j^{\mathrm{out}},w_\perp)=\mathcal B(U_j^{\mathrm{in}},w_\perp)=0$. In particular

$$
\mathcal B(w,w)
=-i\sum_j|A_j^{\mathrm{out}}(w)|^2
+i\sum_j|A_j^{\mathrm{in}}(w)|^2
+\mathcal B(w_\perp,w_\perp).
\tag{18}
$$

Applying (12)–(13) separately to these $2N$ tails recovers the actual incoming and outgoing coordinates of $\mathcal G(z)f$ from finitely many physical compact entries at each $R$, with the stated error. No completeness of this finite frame is asserted. In particular its unexplored complement cannot be discarded to infer a reflection matrix or a boundary condition from these coordinates alone.

## Quantitative annulus response

For the fixed ratio cutoff in (3), the exact outgoing phase $\varphi'(r)=2r^2/\sqrt{21}$ and slice measure $r^{-2}dr$ give

$$
\|c_R\|^2=A_uR+o(R),\qquad
A_u=\frac{\|v\|^2}{21}
\int_1^2s^2|\zeta'(s)|^2\,ds>0.
\tag{19}
$$

Suppose a particular actual response has $|\beta_u(z;f)|\ge b>0$. For every sufficiently large $R$ with $D_u(z)R^{-1/2}\|f\|\le b/2$, equations (8)–(9) and Cauchy–Schwarz imply

$$
\boxed{
\|\mathbf1_{\operatorname{supp}c_R}\mathcal G(z)f\|
\ge\frac{b}{2\|c_R\|}
=\frac{b}{2\sqrt{A_u}}R^{-1/2}(1+o(1)).
}
\tag{20}
$$

Thus a nonzero measured boundary coefficient forces normal response mass in every sufficiently distant dyadic tube annulus. Summing the squared estimate over disjoint dyadic annuli gives a lower bound of order $R^{-1}$ for its squared tail norm. This implication is conditional only on the stated nonzero coefficient; it does not assume a boundary expansion of the entire response in the constructed tails. The corresponding finite physical probe is $I_hc_R/\|I_hc_R\|$, by (14) and asymptotic isometry. No sharp physical spatial support for the Fourier-integral transfer is needed for that probe statement.

## Radius and cutoff cost

The growing norm in (19) cannot be removed by spreading a real radial cutoff over an arbitrarily large interval. For an absolutely continuous real $\chi$ with $\chi(R)=1$ and $\chi(L)=0$, Cauchy–Schwarz yields the sharp capacity bound

$$
1\le
\left(\int_R^Lr^2|\chi'(r)|^2dr\right)
\left(\int_R^Lr^{-2}dr\right),
$$

$$
\boxed{
\int_R^Lr^2|\chi'|^2dr
\ge\frac{RL}{L-R}\ge R.
}
\tag{21}
$$

The optimal Sobolev profile is $(r^{-1}-L^{-1})/(R^{-1}-L^{-1})$; smooth cutoffs approximate its energy. For a smooth such cutoff and the complete outgoing tail, project $[K,\chi]u$ on the slice direction $u$ and take the imaginary part. Terms containing $\chi''$ or real Jacobian derivatives then disappear, and the outgoing radial current gives

$$
\boxed{
\|[K,\chi]u\|^2
\ge\frac{\|v\|^2}{21}\bigl(1-O(R^{-3})\bigr)
\frac{RL}{L-R}.
}
\tag{22}
$$

The relative $O(R^{-3})$ comes from the bounded forced-transport derivatives against the phase derivative of order $r^2$; it is uniform for $r\ge R$. Thus the lower bound survives arbitrary transition width and arbitrary real $\chi''$. Standard smooth capacity cutoffs attain the order $\sqrt R$. For $0\le\chi\le1$ and bounded real $\lambda$, it follows that

$$
\|(K-\lambda)(\chi u)\|
\ge\|[K,\chi]u\|-\|(K-\lambda)u\|
\ge c_u\sqrt R-O_{u,\lambda}(1).
\tag{23}
$$

This explains why (12) uses the two separate cutoff sources instead of assuming that $a_R$ approaches $u$ in the minimal graph norm.

The physical normal position and outgoing momentum at a cutoff ending at $L$ have sizes

$$
Q=O(h^{1/3}L),\qquad
P_s=O(h^{2/3}L^2).
\tag{24}
$$

Hence remaining in a shrinking physical normal neighborhood requires $L=o(h^{-1/3})$. The scales $R\ll L\ll h^{-1/3}$ are kinematically compatible with the near-optimal cost in (22). Reaching a fixed physical normal radius instead uses $L\asymp h^{-1/3}$ and is not a shrinking-normal limit.

The existing transfer controls each fixed compact profile, with constants depending on its seminorms. It therefore permits a sufficiently slow diagonal for (13): choose $R_j\to\infty$, then choose $h_j$ along the already selected physical subsequence so that all finitely many source, Gram, resolvent-entry, and transfer errors are small and $h_j^{1/3}R_j\to0$. It gives no stated power-law choice $R(h)$ or a uniform matching estimate at a fixed physical radius. Kinematic choices such as $R=h^{-\alpha}$ with $0<\alpha<1/3$ do not by themselves bound those analytic errors.

The new boundary information is therefore the actual compact-entry formula (13), its rate in normal radius, and the finite incoming/outgoing coordinates (17). Determining their physical reflection relation requires the remaining BFSS matching information. None of the formulas replaces that information by a selected self-adjoint normal extension.
