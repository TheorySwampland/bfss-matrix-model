# Normal fast Gaussian curvature

Date: 2026-10-14. Batch: 042. Status: an explicit covariant approximate fast vacuum on the SU(4) scalar \(3+1\) cone, with charge defect linear in the SU(3) child curvature. The deduction is new and awaits independent review. The [entry](../ENTRY.md) was read in full. This is a frozen full-fiber result; it does not assert a global deformation or a common vacuum at a noncommuting child.

## Result

Use the real bracket \([U,V]_{\mathbb R}=(UV-VU)/i\), the trace metric, and the SU(4) block tuple

$$
b_i=
\begin{pmatrix}
c_iI_3/4+B_i&0\\
0&-3c_i/4
\end{pmatrix},
\qquad
R=|c|,\qquad e=c/R,\qquad
|B|<\epsilon R.
\tag{1}
$$

Here \(B_i\) is an arbitrary traceless Hermitian \(3\)-by-\(3\) matrix; the child tuple need not commute. Fix sufficiently small \(\epsilon>0\). The cross-block real color space is

$$
\mathfrak n\simeq\mathbb C^3_{\mathbb R},\qquad
K_i=\operatorname{ad}_{\mathbb R}(b_i)|_{\mathfrak n},
\qquad K_i z=-i(c_iI_3+B_i)z.
\tag{2}
$$

Each \(K_i\) is real skew. Set

$$
F_{ij}=[B_i,B_j]_{\mathbb R},\qquad
\kappa(B)^2=\sum_{i<j}\|F_{ij}\|_{\mathrm{HS}}^2.
\tag{3}
$$

On the frozen external fiber with \(Y_e=0\), let \(E_v(b)\) be the exact longitudinally reduced fast charge of the supplied [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). There is a smooth even rank-one projection \(P_{\mathrm{app}}(b)\), exactly gauge and Spin(9) covariant and central-torus neutral, such that a local normalized section satisfies

$$
\boxed{
\|E_v(b)\chi_{\mathrm{app}}(b)\|_{\mathcal W_R^s}
\le C_s\frac{\kappa(B)}{R^{3/2}}.
}
\tag{4}
$$

This holds uniformly over unit real supercharge spinors \(v\), for every prescribed finite oscillator order \(s\). The norm \(\mathcal W_R^s\) is the standard oscillator Sobolev norm after the unitary rescaling \(t=\sqrt R\,Y\); local orthonormal frames give uniformly equivalent norms.

Consequently the nonnegative averaged frozen form

$$
H_{\mathrm{ext}}(b)=\frac1{16}\sum_{\alpha=1}^{16}E_\alpha(b)^2
\tag{5}
$$

obeys

$$
\boxed{
0\le\inf\sigma(H_{\mathrm{ext}}(b))
\le C\frac{\kappa(B)^2}{R^3}.
}
\tag{6}
$$

Using the supplied neutral one-charge kernel and reduced inverse, one also obtains

$$
\boxed{
\|P_{\mathrm{app}}(b)-P_v(b)\|_{L^2_f\to\mathcal W_R^s}
\le C_s\frac{\kappa(B)}{R^2}.
}
\tag{7}
$$

The same bound holds for \(P_{\mathrm{cov}}-P_v\), where \(P_{\mathrm{cov}}\) is the spectral-average covariant projection constructed as in [covariant fast-line moment](covariant-fast-moment.md). The construction below does not divide by a child eigenvalue difference or use regularity of the SU(3) commuting variety.

## External algebra

The external representation makes the curvature identity explicit:

$$
[K_i,K_j]z=-iF_{ij}z,\qquad
\|[K_i,K_j]\|\le C\kappa(B).
\tag{8}
$$

The bracket on the left is the ordinary commutator of real linear operators. The small relative cone gives

$$
\|K_e^{-1}\|\le C/R,\qquad
\|K_i\|\le CR.
\tag{9}
$$

Only the external separation enters (9).

In a spatial frame with distinguished direction \(e\), the exact frozen Gauss substitution is

$$
P_a=p_{Y_a}\quad(a\ne e),\qquad
P_e=-K_e^{-1}\sum_{a\ne e}K_ap_{Y_a}.
\tag{10}
$$

Thus the scalar fast kinetic term is

$$
T_G=\frac12p_Y^TGp_Y,\qquad
G=I+\mathsf D\mathsf K^{-1}\mathsf K^{-*}\mathsf D^*,
\tag{11}
$$

where \(\mathsf Kw=[w,b_e]_{\mathbb R}\) and
\(\mathsf Dw=\Pi_{e^\perp}[w,b]_{\mathbb R}\).
The complete coefficient \(G-I=O(|B|^2/R^2)\) is retained.

The frozen charge is

$$
E_v=
\theta_f\cdot\sum_i P_i\otimes\gamma^iv
-
\theta_f\cdot
\sum_{i<j}(K_iY_j-K_jY_i)\otimes\gamma^{ij}v.
\tag{12}
$$

The real symmetric gamma matrices satisfy
\(\gamma^{ij}=\gamma^i\gamma^j\) for \(i<j\).
Spinor averaging removes the scalar mixed momentum-position term:

$$
H_{\mathrm{ext}}
=T_G+\frac12\|J_bY\|^2+\widetilde M(b),
\qquad
(J_bY)_{ij}=K_iY_j-K_jY_i.
\tag{13}
$$

Positivity in (5) holds on the whole fast Clifford fiber before central neutrality is imposed. The source's neutral restriction is needed later for the individual rank-one kernel and reduced inverse.

The physical quadratic potential additionally contains

$$
\mathcal C_B(Y)=
\sum_{i<j}
\operatorname{tr}
F_{ij}\bigl[-i(Z_iZ_j^\dagger-Z_jZ_i^\dagger)\bigr],
\qquad
|\mathcal C_B(Y)|\le C\kappa(B)|Y|^2,
\tag{14}
$$

where \(Y_i\) has upper-right block \(Z_i\). The scalar lower-right block does not contribute to the child-curvature pairing.

For completeness, with

$$
V_{F,f}=-\frac i2\theta_f^T
\left(\sum_iK_i\otimes\gamma^i\right)\theta_f,
\tag{15}
$$

the Clifford contraction of (12) gives

$$
\begin{aligned}
\widetilde M-V_{F,f}
=\frac i{16}\theta_f^T
\bigg[
&\sum_{a\ne e}
K_e^{-1}[K_e,K_a]\otimes\gamma^a\\
&+\sum_{\substack{a<b\\a,b\ne e}}
K_e^{-1}[K_a,K_b]\otimes
\gamma^e\gamma^a\gamma^b
\bigg]\theta_f.
\end{aligned}
\tag{16}
$$

Only the skew part of the real coefficient contributes to the Clifford bilinear; its symmetric part has zero trace. In particular,

$$
\|\widetilde M-V_{F,f}\|
\le C\kappa(B)/R.
\tag{17}
$$

This is a direct curvature identity, independent of a description of the child commuting locus.

## Normal slice

Let \(\mathcal V=\mathbb R^9\otimes\mathfrak n\) and define

$$
L:\mathfrak n\longrightarrow\mathcal V,\qquad
Lw=(K_iw)_i,\qquad
S=L^*L=-\sum_iK_i^2.
\tag{18}
$$

The sign of \(L\) is immaterial for its range: it spans the external infinitesimal gauge orbit. The bounds

$$
cR^2I\le S\le CR^2I
\tag{19}
$$

follow from (9). Define the orthogonal projection and normal space

$$
\Pi=I-LS^{-1}L^*,\qquad
N_b=\operatorname{Ran}\Pi=\ker L^*.
\tag{20}
$$

The dimension of \(N_b\) is \(48\) real. Normality is the equation
\(\sum_iK_iq_i=0\).

Let \(\mathcal V_e=\{y:y_e=0\}\). The constant linear map between the two frozen slices is

$$
A_b=\Pi|_{\mathcal V_e}:\mathcal V_e\longrightarrow N_b,
\qquad q=A_by.
\tag{21}
$$

It is invertible, with explicit inverse

$$
y=q+Lw(q),\qquad
w(q)=-K_e^{-1}q_e.
\tag{22}
$$

Indeed, the right side has vanishing \(e\)-component and projection \(q\). Both \(A_b\) and its inverse have uniformly bounded norms in the relative cone. Use its positive linear half-density to identify the two \(L^2\) fibers unitarily.

The momentum transformation is exact: the vector \(P\) in (10) becomes \(p_q\in N_b\). Its transverse components are the original \(p_Y\), and its remaining component is uniquely determined by \(\sum_iK_iP_i=0\). Thus the complete kinetic term (11) becomes Euclidean kinetic energy on \(N_b\); no approximation to \(G\) is made.

The potential shear is explicitly curvature:

$$
(J_bLw)_{ij}=[K_i,K_j]w.
\tag{23}
$$

Consequently the unitarily transformed charge is

$$
U_bE_vU_b^{-1}
=\widehat E_v+\mathcal R_v(q),
\tag{24}
$$

where

$$
\begin{aligned}
\widehat E_v
&=\theta_f\cdot C_vp_q
-\theta_f\cdot
\sum_{i<j}(K_iq_j-K_jq_i)\otimes\gamma^{ij}v,\\
C_vq&=\sum_iq_i\otimes\gamma^iv,\\
\mathcal R_v(q)
&=-\theta_f\cdot
\sum_{i<j}[K_i,K_j]w(q)\otimes\gamma^{ij}v.
\end{aligned}
\tag{25}
$$

For unit real \(v\), \(C_v\) is a real isometry. Equations (8), (9), and (22) give

$$
\|\mathcal R_v(q)\|\le C\frac{\kappa(B)}R|q|.
\tag{26}
$$

There is no derivative error in (24), since the frozen slice change is constant and its half-density is constant on the fast fiber.

## Gaussian and fermion line

Define

$$
\mathcal D=\sum_iK_i\otimes\gamma^i,\qquad
W_c=S^{1/2},\qquad
W=I_9\otimes W_c,\qquad
\Omega=(\Pi W\Pi)|_{N_b}.
\tag{27}
$$

The real matrix \(\mathcal D\) is skew. By decreasing \(\epsilon\) once, its singular values and the eigenvalues of \(\Omega\) lie between \(cR\) and \(CR\). This follows by comparison with the scalar-center matrices and uses no child gap.

Let

$$
|\mathcal D|=(-\mathcal D^2)^{1/2},\qquad
J=\mathcal D|\mathcal D|^{-1}.
\tag{28}
$$

Then \(J\) is an orthogonal complex structure on the real fast fermion space. Choose the one-dimensional fermion vacuum line by the annihilation equation

$$
\theta_f\cdot(ia-Ja)\,\Omega_F=0
\qquad\text{for every real fast fermion vector }a.
\tag{29}
$$

With the sign conventions in (12) and (15), this is the sign that agrees with the scalar-center cancelling vacuum. Equation (29) specifies the line independently of the phase of a normalized section.

On \(N_b\) let

$$
\chi_B(q)=c_\Omega
\exp\left(-\frac12q^T\Omega q\right)
\tag{30}
$$

be the normalized positive Gaussian, and put
\(\widehat\chi_{\mathrm{app}}=\chi_B\Omega_F\).
Transport its rank-one projection back by \(U_b^{-1}\) to define \(P_{\mathrm{app}}\).

All matrix operations in (18), (20), and (27)--(28) are smooth functional calculus on uniformly separated positive spectra. They are equivariant under the block gauge group and under spatial rotation with its Spin(9) fermion lift. The projection \(P_{\mathrm{app}}\) is therefore intrinsically covariant; no global phase choice is needed.

The external central color complex structure commutes with every \(K_i\), hence with the constructed bosonic frequency and fermion vacuum projection. The bosonic Gaussian is neutral. The fermion vacuum line has the same discrete central charge and parity as at \(B=0\), since the interpolation \(B\mapsto tB\) does not close a frequency gap. At the scalar center there are three root planes, each with eight filled and eight empty fermion modes. Thus the constructed line is central-neutral and even.

## Sylvester estimate

The Clifford algebra gives the exact square

$$
-\mathcal D^2
=S\otimes I-\sum_{i<j}[K_i,K_j]\otimes\gamma^{ij}.
\tag{31}
$$

If \(X=|\mathcal D|-W_c\otimes I\), then

$$
|\mathcal D|X+X(W_c\otimes I)
=-\sum_{i<j}[K_i,K_j]\otimes\gamma^{ij}.
\tag{32}
$$

For positive matrices \(A,B\ge cRI\), the inverse of \(X\mapsto AX+XB\) is

$$
C\longmapsto\int_0^\infty e^{-tA}Ce^{-tB}\,dt,
\tag{33}
$$

with operator norm at most \(C/R\). Applying this to (32) proves

$$
\bigl\||\mathcal D|-W_c\otimes I\bigr\|
\le C\kappa(B)/R.
\tag{34}
$$

Similarly,

$$
[S,K_i]=-\sum_j
\bigl(K_j[K_j,K_i]+[K_j,K_i]K_j\bigr),
\tag{35}
$$

and hence \(\|[S,K_i]\|\le CR\kappa(B)\). The identity

$$
W_c[W_c,K_i]+[W_c,K_i]W_c=[S,K_i]
\tag{36}
$$

therefore gives \(\|[W_c,K_i]\|\le C\kappa(B)\).

Put \(U=WL-LW_c\). Its components are \([W_c,K_i]\), and differentiation is not involved. Since \(W_c\) commutes with \(S^{-1}\),

$$
[W,\Pi]=-US^{-1}L^*+LS^{-1}U^*.
\tag{37}
$$

Equations (19) and (36) now imply

$$
\|[W,\Pi]\|\le C\kappa(B)/R.
\tag{38}
$$

For \(q\in N_b\), one has
\((W-\Omega)q=(I-\Pi)[W,\Pi]q\).
Also \(C_vW=(W_c\otimes I)C_v\). Combining (34) and (38) gives

$$
\boxed{
\|C_v\Omega-|\mathcal D|C_v\|_{N_b\to\mathfrak n\otimes\mathbb R^{16}}
\le C\kappa(B)/R.
}
\tag{39}
$$

Thus the mismatch is controlled by explicit curvature identities and Sylvester inverses. No distance estimate to the child commuting set is used.

## Charge defect

On the normal space,

$$
\mathcal DC_vq
=\left(\sum_iK_iq_i\right)\otimes v
+\sum_{i<j}(K_iq_j-K_jq_i)\otimes\gamma^{ij}v.
\tag{40}
$$

The first term is zero. Therefore

$$
\widehat E_v=\theta_f\cdot(C_vp_q-\mathcal DC_vq).
\tag{41}
$$

Since \(p_q\chi_B=i\Omega q\,\chi_B\), application to the product vacuum gives

$$
\begin{aligned}
\widehat E_v\widehat\chi_{\mathrm{app}}
={}&
\theta_f\cdot(iI-J)C_v\Omega q\,
\widehat\chi_{\mathrm{app}}\\
&+
\theta_f\cdot J(C_v\Omega-|\mathcal D|C_v)q\,
\widehat\chi_{\mathrm{app}}\\
={}&
\theta_f\cdot J(C_v\Omega-|\mathcal D|C_v)q\,
\widehat\chi_{\mathrm{app}}.
\end{aligned}
\tag{42}
$$

The first term vanishes by (29). The remaining coefficient is bounded by (39). The charge shear in (26) has the same bound.

The scaled matrices \(\Omega/R\) stay in a fixed compact set of positive matrices. Thus, for every prescribed finite order and orthonormal coordinates \(q_\ell\) on \(N_b\),

$$
\sum_{\ell=1}^{48}
\|q_\ell\widehat\chi_{\mathrm{app}}\|_{\mathcal W_R^s}
\le C_sR^{-1/2}.
\tag{43}
$$

The same estimate holds for each linear-\(q\) multiplier with a uniformly bounded coefficient. The bounded linear slice change preserves these oscillator norm estimates. Equations (24), (26), (39), and (42)--(43) prove (4).

The Gaussian belongs to the full-fiber Schwartz core. Consequently,

$$
\langle\chi_{\mathrm{app}},H_{\mathrm{ext}}\chi_{\mathrm{app}}\rangle
=\frac1{16}\sum_\alpha
\|E_\alpha\chi_{\mathrm{app}}\|^2
\le C\kappa(B)^2/R^3,
\tag{44}
$$

which proves (6). No artificial fast Dirichlet boundary is imposed in this statement.

## Projection comparison

The supplied neutral fast-line lemma applies to the \(3+1\) partition near its scalar-block locus. After the unitary scaling \(t=\sqrt R\,Y\), it gives an even rank-one kernel \(P_v\) and a uniformly bounded reduced inverse of the dimensionless charge, improving one oscillator order. Thus the physical reduced inverse satisfies

$$
\|E_{v,\perp}^{-1}\|_{\mathcal W_R^s\to\mathcal W_R^{s+1}}
\le C_sR^{-1/2}.
\tag{45}
$$

Because \(\chi_{\mathrm{app}}\) is neutral,

$$
(1-P_v)\chi_{\mathrm{app}}
=E_{v,\perp}^{-1}E_v\chi_{\mathrm{app}}.
\tag{46}
$$

Equations (4) and (45) give

$$
\|(1-P_v)\chi_{\mathrm{app}}\|_{\mathcal W_R^s}
\le C_s\kappa(B)/R^2.
\tag{47}
$$

For a sufficiently small fixed cone, the right side in the \(L^2\) norm is small because \(\kappa(B)/R^2\le C\epsilon^2\). Normalize \(P_v\chi_{\mathrm{app}}\) with its inherited phase. The rank-one projection identity and the uniform oscillator bounds of the source section then convert (47) into (7).

In particular, for any two unit spinors,

$$
\|P_v-P_w\|_{L^2_f\to\mathcal W_R^s}
\le C_s\kappa(B)/R^2.
\tag{48}
$$

Let \(A(b)\) be the normalized spinor-sphere average of \(P_v(b)\). It has one eigenvalue near one and the remaining spectrum near zero on a sufficiently small cone. The resolvent contour around the first eigenvalue, as in the covariant fast-line construction, transfers (48) to

$$
P_{\mathrm{cov}}=\mathbf1_{(1/2,\infty)}(A),
\qquad
\|P_{\mathrm{cov}}-P_v\|_{L^2_f\to\mathcal W_R^s}
\le C_s\kappa(B)/R^2.
\tag{49}
$$

Alternatively, \(P_{\mathrm{app}}\) itself is already an intrinsic covariant approximate fast line with the charge defect (4).

## Commuting specialization and scope

When the child commutes, all \([K_i,K_j]\) vanish. Equations (23), (34), and (38) then vanish exactly, so (42) is zero for every \(v\). The construction reduces to the usual common fast vacuum. After simultaneous child diagonalization, its three external root frequencies are \(|c+\beta_a|\); in the original slice the Gaussian for each root has exponent

$$
-\frac12|c+\beta_a|\,Y_a^TG_a^{-1}Y_a,
\qquad
G_a=I+
\frac{(c+\beta_a)_\perp(c+\beta_a)_\perp^T}
{(c+\beta_a)_e^2}.
\tag{50}
$$

For a noncommuting child, the construction gives a controlled approximate line, not a common kernel. This is consistent with the [common fast-kernel obstruction](common-fast-kernel.md).

The estimate (6) concerns the averaged frozen operator (5). The actual external oscillator quadratic part is

$$
H_{\mathrm{quad}}
=H_{\mathrm{ext}}+\mathcal C_B
-\bigl(\widetilde M-V_{F,f}\bigr).
\tag{51}
$$

The extra terms in (14) and (17) can have a vacuum size \(O(\kappa(B)/R)\). This note does not establish an \(O(\kappa(B)^2/R^3)\) bound for (51) or claim that its ground energy is zero. The full slice operator also has the finite-\(Y\) metric, affine Gauss-spin, density, and slow-fast coupling terms.

The fixed relative external gap and the small scalar-block neighborhood are essential to the inverse, square-root, and one-charge gap estimates. Child collisions are allowed throughout. Global chart gluing, ungauged angular control, a common complex form for an exhausting child, and spectral exclusion are separate questions.
