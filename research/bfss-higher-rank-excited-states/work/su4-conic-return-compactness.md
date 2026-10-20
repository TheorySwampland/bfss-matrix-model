# SU(4) conic return compactness

Date: 2026-10-20. Batch: 061. Status: a proved compactness module for a cone-supported, energy-filtered return error with the complete child spectrum, and a noncompact model for an unmatched conic interface at an inherited threshold. The module does not assert that the actual remaining active return already has its required factorization. The exact global matched principal and its physical reconstruction remain separate requirements. The unit [entry](../ENTRY.md) was read in full.

The complete-child inverse and radiation-free division are those of [complete product radiation-free division](complete-product-radiation-free-division.md). The exact source enlargement, partial spectator defect, and mismatch elimination are those of [coisometric return reduction](su4-coisometric-return-reduction.md). No child spectral component, source defect, or finite reference coordinate is removed here.

## Complete product graph

Let

$$
\mathscr H=L^2(\mathbb R^d_y;\mathscr H_b),\qquad
L=h+T_y,\qquad
T_y=-\tfrac12\Delta_y,\qquad h\ge0,
\qquad r=\langle y\rangle.
\tag{1}
$$

The child space is a physical BFSS child space, a finite sum of its local coordinate spaces, or another finite-dimensional local configuration realization with the same properties below. It is not an arbitrary abstract Hilbert space with no local compactness. Retain its complete spectrum and all physical symmetry restrictions.

Write

$$
\mathcal V=D((L+1)^{1/2}).
\tag{2}
$$

The required local properties are:

* The form graph has the global multiplier estimate \(\|mu\|_{\mathcal V}\le C(\|m\|_\infty\|u\|_{\mathcal V}+\|\nabla m\|_\infty\|u\|_{\mathscr H})\). Bounded smooth scalar cutoffs therefore preserve it uniformly.
* The operator domain has a bounded map to local \(H^2\) on each bounded configuration region.
* On a bounded region the form graph is bounded by the local \(H^1\) norm, with the usual finite fermion coefficient.

These properties hold for the original child BFSS operator and for its positive reference with a bounded penalty. The constant principal coefficients of the BFSS charge give the global multiplier estimate; local ellipticity alone would not imply it for an arbitrary operator with growing principal coefficients. A bounded penalty changes neither the operator domain nor the equivalent form graph. In the local elliptic estimate its contribution is bounded by the Hilbert norm; it need not be local or commute with a child cutoff.

For \(f\in C_c^\infty(\mathbb R)\), every fixed real \(a\) satisfies

$$
f_a(L):=r^{-a}f(L)r^a:
\mathscr H\longrightarrow D(L)
\quad\text{bounded}.
\tag{3}
$$

Here and below a weighted expression is first defined on compactly supported vectors and then extended by its stated bound.

There is an elementary complete-child proof of (3). After the outer Fourier transform the multiplier is

$$
f(h+|p|^2/2).
\tag{4}
$$

The child spectral theorem gives uniform bounds on every outer momentum derivative of (4), including after multiplication by any fixed power of \(h\). The multiplier vanishes for \(|p|\) beyond a fixed radius, since \(h\ge0\) and \(f\) has compact support. Its operator-valued convolution kernel, the corresponding kernel with one or two outer derivatives, and the kernel after multiplication by \(h\) therefore decrease faster than any power of the outer displacement.

The inequality

$$
r(y)^{\pm a}r(y')^{\mp a}
\le C_a\langle y-y'\rangle^{|a|}
\tag{5}
$$

and the Schur test give the weighted bounds. Differentiating the outer weight in \(r^{-a}f(L)r^a\) adds bounded logarithmic derivatives. Thus both \(h f_a(L)\) and \(T_y f_a(L)\) are bounded. This proves (3) without a child LAP, a child eigenfunction expansion, or a child moment assumption.

## Compact conic factor

Let \(\beta\) be a proper child radius. Choose a real smooth multiplier \(\chi(b,y)\), with uniformly bounded first derivatives, such that

$$
\operatorname{supp}\chi\subset\{\beta\le C r\}.
\tag{6}
$$

Let \(\mathscr C_b\) be a child source space and let

$$
C:\mathscr C_b\longrightarrow\mathscr H_b
\tag{7}
$$

be bounded. Extend it by the identity in \(y\). It can be the entire inherited child source column, including its proper channels and finite border. In particular it commutes with every outer multiplier, but it need not commute with \(h\) or have any child spatial moment.

For \(\nu>2s\), put

$$
M=r^{-\nu/2}\chi,\qquad
A=M f(L)C r^s,\qquad
\sigma=\nu/2-s>0.
\tag{8}
$$

Then

$$
\boxed{
A:L^2_y(\mathscr C_b)\longrightarrow\mathcal V
\quad\text{is compact}.
}
\tag{9}
$$

Indeed the exact placement in (8) gives

$$
A=r^{-\sigma}\chi f_s(L)C.
\tag{10}
$$

The right side of (10) is bounded into \(\mathcal V\) by (3). If \(\theta_R(r)\) is a smooth cutoff equal to one for \(r\le R\), with its derivative supported at \(r\asymp R\), the form multiplier estimate gives

$$
\|(1-\theta_R)A\|_{\mathscr C\to\mathcal V}
\le C R^{-\sigma}.
\tag{11}
$$

This estimate includes the derivative of the cutoff and of \(r^{-\sigma}\). Those terms have an additional inverse outer radius.

For fixed \(R\), the output of
\(\theta_R r^{-\sigma}\chi f_s(L)C\)
lies in a bounded child-and-outer region, by (6). The factor \(f_s(L)\) gives local \(H^2\) control there. Rellich compactness from local \(H^2\) to local \(H^1\), followed by the local bound for the form graph, proves that \(\theta_RA:\mathscr C\to\mathcal V\) is compact. Equation (11) proves (9).

The cone is used at the output of \(\chi f_s(L)\). No support is assigned to \(f(L)\chi\), to \(C^*\), or to a subsequent product resolvent. This placement is what supplies compactness despite the unrestricted internal continuum.

## Filtered form error

Let \(\mathcal B:\mathcal V\to\mathcal V^*\) be bounded and let the actual form error under consideration have the representation

$$
Q_\nu=M^*\mathcal B M,\qquad
\mathcal E=C^*f(L)Q_\nu f(L)C,
\tag{12}
$$

where \(f\) is real. Then

$$
\boxed{
r^s\mathcal E r^s=A^*\mathcal B A
\quad\text{is compact on }L^2_y(\mathscr C_b)
\qquad(\nu>2s).
}
\tag{13}
$$

The adjoint in (13) is the form adjoint \(\mathcal V^*\to\mathscr C\). Hermiticity of \(\mathcal B\) is unnecessary for compactness; it is required separately if this term is used in a reflected optical identity.

This factorization includes local first-form errors whose coefficients and graph norm are \(O(r^{-\nu})\) in the cone. To see the placement, choose \(\chi=1\) on the coefficient support, with padding inside a slightly larger cone. Conjugate each local form factor by \(r^{\nu/2}\). The logarithmic derivative of that weight is \(O(r^{-1})\), so the conjugated form is bounded \(\mathcal V\to\mathcal V^*\). The padded \(\chi\) can be inserted on both form slots without altering the form.

It also includes bounded-overlap dyadic form sums. Suppose \(\chi_j\) are padded cone cutoffs at \(r\asymp2^j\), the actual form has the representation \(Q_\nu=\sum_{j,k}\chi_j^*Q_{jk}\chi_k\), and the block form \(Q_{jk}\) is bounded between the corresponding graphs by

$$
C_N\,2^{-\nu(j+k)/2}(1+|j-k|)^{-N}.
\tag{14}
$$

Use
\[
A_j=2^{-\nu j/2}\chi_jf(L)Cr^s
\]
and let the bounded middle form act on the direct sum of the local form graphs. The same proof applies: bounded overlap and the local BFSS form graph give \(\sum_j\|\chi_jv\|_{\mathcal V}^2\le C\|v\|_{\mathcal V}^2\), so the sum over \(j\ge J\) has norm \(O(2^{-\sigma J})\), while a finite sum has local Rellich compactness. Thus the module tolerates summable radial off-diagonal tails. An actual nonlocal Schur term must supply such a decomposition or another valid factorization; a pointwise decay label alone is insufficient.

For the desired source gain \(\nu=5/2\), (13) permits

$$
1<s<\frac54.
\tag{15}
$$

At the frequently used value \(s=9/8\), the compact factor has exterior tail \(O(R^{-1/8})\). This is a sufficient norm approximation rate; it does not claim the sharper rate of a doubly exterior annular form.

## Exact child preconditioning

Return to the actual complete deep-child principal. With the entire child column \(B_3\), including every proper source and finite border, put

$$
h_3=H_3+B_3B_3^*,\qquad
M_3(z)=1-B_3^*(h_3+T_y-z)^{-1}B_3.
\tag{16}
$$

For nonreal \(z\) its exact inverse is

$$
N(z)=M_3(z)^{-1}
=1+B_3^*(H_3+T_y-z)^{-1}B_3.
\tag{17}
$$

The complete-product theorem supplies the separately continuous weighted boundary kernels

$$
N^\pm(E):X_s^{\rm out}\longrightarrow X_{-s}^{\rm out},
\qquad s>1.
\tag{18}
$$

Suppose the genuine remaining error \(\mathcal E^\pm(E)\) is a finite sum of terms (12), or of their dyadic version (14), with norm-continuous weighted factors and with \(\nu>2s\). The model \(h\) in those factors may be \(H_3\), its bounded positive reference, or an admitted local elliptic coordinate product. The exterior weight is the same one as in (18).

Then

$$
N^\pm(E)\mathcal E^\pm(E):
X_{-s}^{\rm out}\longrightarrow X_{-s}^{\rm out}
\quad\text{is compact},
\tag{19}
$$

and is norm continuous on the selected compact energy interval. The exact conjugation proving the claim is

$$
r^{-s}N^\pm\mathcal E^\pm r^s
=
\bigl(r^{-s}N^\pm r^{-s}\bigr)
\bigl(r^s\mathcal E^\pm r^s\bigr).
\tag{20}
$$

For clarity, the second factor is the canonical closure \(K_s=\overline{r^s\mathcal E^\pm r^s}\) proved compact in (13). The weighted error is defined by \(\widetilde{\mathcal E}^\pm=r^{-s}K_sr^{-s}:X_{-s}^{\rm out}\to X_s^{\rm out}\); it agrees with the original form on the common core. Thus (20) is an identity of bounded operators, with this unique continuous extension understood. The first factor is bounded and the second is compact. Consequently

$$
1-N^\pm(E)\mathcal E^\pm(E)
\quad\text{is Fredholm of index zero on }X_{-s}^{\rm out}.
\tag{21}
$$

This proves the previously missing compactness implication for the specified conic, filtered source class. It does not identify an arbitrary active return with (21). That identification still needs an exact nonreal block identity, its admitted boundary limit, and the original full Gram. In particular (17) is not used as an inverse bounded on \(X_{-s}^{\rm out}\), and two boundary resolvents are not multiplied without their displayed source spaces.

If the actual coordinate is normalized by massive graph factors, those factors must be included in \(C\), \(\mathcal B\), or the graph spaces with their established mappings. They cannot replace the energy smoothing in (3): an order-two local form between two inverse first-order massive factors can remain order zero and fail local compactness.

## Raw interface obstruction

The energy localization in (12) does not make an unmatched conic commutator compact. There is an explicit model at an inherited threshold.

Take \(x,y\in\mathbb R^9\), \(z=(x,y)\), \(\rho=|z|\), and

$$
T=-\tfrac12\Delta_z,\qquad
L_{\rm mod}=\lambda+T,\qquad E=\lambda.
\tag{22}
$$

Choose a nonconstant \(\psi\in C^\infty([0,1])\), constant near both endpoints, and set

$$
\chi_0(z)=\psi\!\left(\frac{|x|^2}{|x|^2+|y|^2}\right).
\tag{23}
$$

The transition can be confined to any prescribed comparable-scale cone. It is homogeneous of degree zero away from the origin and satisfies

$$
|\nabla\chi_0|\le C\rho^{-1},\qquad
|\Delta\chi_0|\le C\rho^{-2}.
\tag{24}
$$

Let \(\zeta(\rho)=0\) for \(\rho\le1\) and \(\zeta(\rho)=1\) for \(\rho\ge2\), with a smooth transition, and put \(\chi_{\rm ext}=\zeta\chi_0\). This is globally smooth and has the bounds (24). For either cutoff,

$$
C_\chi=[T,\chi]
=-\nabla\chi\cdot\nabla-\tfrac12\Delta\chi,
\qquad C_\chi^*=-C_\chi.
\tag{25}
$$

The operator

$$
A_\chi=T^{-1}C_\chi
\tag{26}
$$

has a bounded extension on \(L^2(\mathbb R^{18})\). One direct proof estimates its adjoint \(-C_\chi T^{-1}\). For \(u=T^{-1}g\), the Fourier identity gives
\(\|\nabla^2u\|_2=\|\Delta u\|_2=2\|g\|_2\).
Hardy applied to each first derivative and Rellich applied to \(u\) give

$$
\|\rho^{-1}\nabla u\|_2
\le\frac{2}{d-2}\|\nabla^2u\|_2,
\qquad
\|\rho^{-2}u\|_2
\le\frac{4}{d(d-4)}\|\Delta u\|_2,
\qquad d=18.
\tag{27}
$$

Together with (24), these prove the bounded adjoint estimate. The argument can be performed first with Fourier cutoffs away from zero and then closed. On compactly supported smooth inputs, (26) is the Newton-potential realization. The dimension \(d>4\) ensures the needed \(L^2\) behavior at infinity.

Choose \(f\in C_c^\infty(1<\rho<2)\), supported where \(|y|\) is bounded away from zero, with \(C_{\chi_0}f\ne0\). Such an \(f\) exists near any point where \(\nabla\chi_0\ne0\). Then \(A_{\chi_0}f\ne0\). Define the unitary dilation

$$
U_Rf(z)=R^{-9}f(z/R).
\tag{28}
$$

For \(R>2\), the entire support of \(U_Rf\) lies in the plateau of the exterior cutoff, so homogeneity gives the exact identity

$$
A_{\chi_{\rm ext}}U_Rf
=U_RA_{\chi_0}f.
\tag{29}
$$

The sequence \(U_Rf\) converges weakly to zero, while the norm of (29) is fixed and positive. Therefore \(A_{\chi_{\rm ext}}\) is noncompact.

This persists after total-energy localization. Let

$$
P=\eta(\lambda+T),\qquad
\eta\in C_c^\infty(\mathbb R),\qquad \eta(\lambda)=1.
\tag{30}
$$

Then
\[
P_R:=U_R^*PU_R=\eta(\lambda+R^{-2}T)\longrightarrow1
\]
strongly on \(L^2\), and boundedness of \(A_{\chi_{\rm ext}}\) gives

$$
PA_{\chi_{\rm ext}}P\,U_Rf
=U_R\bigl(A_{\chi_0}f+o_{L^2}(1)\bigr).
\tag{31}
$$

Thus \(PA_{\chi_{\rm ext}}P\) is noncompact. The spectral cutoff equals one on the increasingly slow sequence and does not alter its principal scaling.

The same sequence prevents any compact extension on a fixed outer weighted space \(X_{-s}^{\rm out}\) that agrees with this operator on its core. Use \(f_R=R^sU_Rf\); its weighted norm remains bounded and it converges weakly to zero in \(X_{-s}^{\rm out}\). Choose a smooth output cutoff \(q(z)\), supported where \(|y|\) is bounded away from zero, such that \(qA_{\chi_0}f\ne0\). On the dilated support of \(q(z/R)\), multiplication by \(r^{-s}R^s\) is uniformly comparable to multiplication by \(|y/R|^{-s}\). Equations (29) and (31) therefore give a fixed positive lower bound for the weighted output norm. This conclusion does not require, or assert, a bounded extension of the raw interface operator on every weighted space.

There is also a precise boundary-limit failure:

$$
(T-i\varepsilon)^{-1}C_{\chi_{\rm ext}}
=\frac{T}{T-i\varepsilon}\,A_{\chi_{\rm ext}}
\longrightarrow A_{\chi_{\rm ext}}
\quad\text{strongly as }\varepsilon\downarrow0.
\tag{32}
$$

For each fixed nonzero \(\varepsilon\), the left side is compact on unweighted \(L^2\). Its adjoint is a sum of decaying coefficients times first or zeroth derivatives of \((T+i\varepsilon)^{-1}\); local Rellich compactness handles a bounded region and coefficient decay handles the exterior. The convergence in (32) cannot be in norm, since the limit is noncompact. Directly, for fixed \(\varepsilon\),

$$
\|(T-i\varepsilon)^{-1}C_{\chi_{\rm ext}}U_Rf\|_2
\le|\varepsilon|^{-1}R^{-2}\|C_{\chi_0}f\|_2
\longrightarrow0,
\tag{33}
$$

whereas (29) has nonzero constant norm.

This model is exactly the free inherited zero-speed corner \(\lambda+T_x+T_y\) at \(E=\lambda\). It is not asserted here to be an established spectral embedding of the full interacting \(H_3\). It suffices to disprove a general argument that cone support, smooth energy cutoff, and nonreal compactness automatically make the interface a compact boundary error.

## Matching requirement

The compactness module applies after the comparison has produced a genuine outer error with \(\nu=5/2\), such as an admitted extraction difference of size \(R^{-3/2}\) paired with a first-order cutoff commutator of size \(R^{-1}\). It does not turn a raw cutoff commutator into that error.

The elementary common-coordinate frame makes the distinction explicit. If \(W=(a,b)^{\mathsf T}\), \(a^2+b^2=1\), and \(P_W=WW^*\), an exact duplicated principal has the boundary kernel

$$
(1-P_W)+W N^\pm W^*,
\tag{34}
$$

with the identity on the redundant coordinate. Its kinetic realization contains the connection
\[
\Gamma_j=[P_W,\partial_jP_W],\qquad
(\partial_j+\Gamma_j)W=W\partial_j.
\]
The terms \(\Gamma_j=O(\rho^{-1})\) and \(\partial_j\Gamma_j=O(\rho^{-2})\) belong to this transported principal. Replacing it by independent diagonal kinetic operators leaves the critical terms exhibited by (29). This is the already identified matched connection, now accompanied by an explicit energy-filtered noncompactness test.

For the actual SU(4) construction the common fine part is accompanied by the complete coarse defect \(AD_U\), persistent child probes, the double-leaf count, and the finite parent border. Formula (34) alone does not describe those coupled coordinates. The remaining construction must retain their original Gram and either establish an exact interface cancellation or construct a coupled boundary principal containing its critical conic terms. Once its remaining error has the filtered conic form (12) or (14), equations (19)–(21) supply compact Fredholm preconditioning with the complete child continuum.
