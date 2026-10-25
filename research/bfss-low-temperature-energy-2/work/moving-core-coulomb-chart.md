# Moving core Coulomb chart

The row-trimmed core configurations admit a single-exponential far-gauge chart whose far field is horizontal at its actual, variable diagonal-cell background. For the complete far-pair threshold, the chart is injective with constants independent of rank, cell count, and the largest center separation. Its exact Jacobian and metric depend only on the core coordinates; arbitrarily large buffer fields remain ordinary retained coordinates.

This supplies the chart missing from [nearest buffer partial gauge](nearest-buffer-partial-gauge.md). It also gives the exact physical kinetic decomposition, including the complete fermionic, auxiliary, near-field, and buffer contributions to Gauss' law. The moving Jacobian is nonlinear, so the earlier affine-determinant scalar half-density bound does not automatically apply. No interacting heat factorization follows from the chart theorem.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The row inverse estimates used below are those proved in [nearest buffer partial gauge](nearest-buffer-partial-gauge.md). The new deductions have not undergone independent review.

## Fixed cell data

Use a core decomposition \(P=\sum_{p=1}^mP_p\), a retained buffer \(Q=1-P\), scalar center vectors \(c_p\), and a scale \(\rho>0\). Let

\[
C_I=\bigoplus_pc_{p,I}P_p,
\qquad
E=\bigoplus_{|c_p-c_q|\ge\rho}\mathfrak g_{pq}^{\rm core}.
\tag{1}
\]

For the injectivity theorem, (1) includes every far pair: omitted distinct core pairs have gap less than \(\rho\). The local graph, Jacobian, and existence arguments also allow a fixed symmetric subcollection of far pairs. All cell projections and masks remain fixed.

Write a full tuple as

\[
X=b+U+\beta,
\qquad
b_I=\bigoplus_p(c_{p,I}P_p+B_{p,I}),
\tag{2}
\]

where \(U\) is offcell in the core and \(\beta\) comprises every buffer-incident coordinate. The trace condition is imposed on the ordinary retained coordinates. No size bound is imposed on \(\beta\).

Let \(U_E\) denote the far restriction and \(U_{\rm near}\) the complementary core offcell restriction. The moving intrinsic slice is

\[
\mathcal M=\{b+U+\beta:
\mathcal G_b^*U_E=0\},
\qquad
\mathcal G_b\xi=i[\xi,b],\quad\xi\in E.
\tag{3}
\]

The adjoint in (3) is restricted to the far core color space. Thus neither the near field nor the buffer is included in the background defining this intrinsic normal condition.

Use the row norm from the buffer construction,

\[
\|A\|_*=\sqrt m\max_p\|P_pA\|_{\rm op},
\qquad
\|T\|_*=\sqrt m\max_p
\|(P_pT_1,\ldots,P_pT_9)\|_{\rm op}.
\tag{4}
\]

It dominates the ordinary operator norms, is submultiplicative in the stated matrix and tuple senses, and makes fixed row masks contractive. Its identity matrix has norm \(\sqrt m\); no argument below replaces that norm by one.

## One far exponential

Suppose initially

\[
\max_{p,I}\|B_{0,p,I}\|_{\rm op}\le\rho/96,
\qquad
u_0:=\|U_0\|_*\le\rho/10000.
\tag{5}
\]

Put \(G_0=\mathcal G_{b_0}|_E\), \(I_0=G_0^*G_0\), and \(R_0=I_0^{-1}G_0^*\). The established row bounds imply

\[
\|R_0T\|_*<2\rho^{-1}\|T\|_*,
\qquad
\|G_0R_0T\|_*<2\|T\|_*.
\tag{6}
\]

For a Hermitian far generator \(w\), use

\[
\|w\|_{\rm g}:=\|G_0w\|_*+\rho\|w\|_*.
\tag{7}
\]

In particular, \(\|R_0T\|_{\rm g}<4\|T\|_*\). Expand the core conjugation exactly as

\[
e^{iw}(b_0+U_0)e^{-iw}
=b_0+U_0+G_0w+N(w),
\tag{8}
\]

where \(N\) contains the exponential remainder on \(b_0\) and the full conjugation change of \(U_0\). Define

\[
\delta b(w)=N(w)_{\rm diag},
\qquad
T(w)=[U_0+G_0w+N(w)]_E.
\tag{9}
\]

The first-order orbit term has no diagonal-cell component. The moving constraint at \(b_0+\delta b(w)\) is exactly equivalent to the fixed-point equation

\[
\boxed{
w=-R_0[U_{0,E}+N_E(w)]
-I_0^{-1}\mathcal G_{\delta b(w)}^*T(w).}
\tag{10}
\]

This follows by multiplying
\(\mathcal G_{b_0+\delta b(w)}^*T(w)=0\)
by \(I_0^{-1}\). It is not a projection onto a fixed normal space followed by an unproved moving-background adjustment.

Here are uniform contraction bounds. Let \(\varepsilon=u_0/\rho\), and work on \(\|w\|_{\rm g}\le8u_0\). The row algebra gives

\[
\begin{aligned}
\|N(w)\|_*&\le81u_0^2/\rho,\\
\|N(w)-N(v)\|_*&\le11\varepsilon\|w-v\|_{\rm g},\\
\|T(w)\|_*&\le10u_0,\\
\|T(w)-T(v)\|_*&\le2\|w-v\|_{\rm g}.
\end{aligned}
\tag{11}
\]

For example, if \(x=\|w\|_*\) and \(z=\|G_0w\|_*\), the commutator series gives
\(\|N(w)\|_*\le xe^{2x}(z+2u_0)\).
On the indicated ball this is at most \(80e^{16\varepsilon}u_0^2/\rho<81u_0^2/\rho\). For the difference, Duhamel's formula on the row-normed tuple space gives

\[
\|N(w)-N(v)\|_*
\le e^{16\varepsilon}
\left[\|w\|_*\|G_0(w-v)\|_*
+\|w-v\|_*\big(\|G_0v\|_*+2u_0\big)\right],
\]

which proves the second bound. These are operator bounds on a normed vector space, whose identity operator has norm one; the matrix identity norm in (4) is never used.

The bilinear moving-background term obeys

\[
\left\|I_0^{-1}\mathcal G_{\delta b}^*T\right\|_{\rm g}
\le36\frac h\rho\|T\|_*,
\qquad h=\max_{p,I}\|\delta b_{p,I}\|_{\rm op}.
\tag{12}
\]

To obtain (12), normalize each far rectangle by its scalar gap. The normalized divergence change has row norm at most \(12h/\rho\), the normalized inertia inverse has norm at most \(64/47\), and the normalized gradient has norm at most \(9/8\). The two terms in (7) are then bounded by \(17(h/\rho)\|T\|_*\) and \(19(h/\rho)\|T\|_*\), respectively.

By (11)–(12), the right side of (10) maps the graph ball into a ball of radius

\[
[4+324\varepsilon+29160\varepsilon^2]u_0<4.04u_0,
\]

and its Lipschitz constant is at most

\[
44\varepsilon+9792\varepsilon^2<0.005.
\tag{13}
\]

For the second number, use bilinearity in (12),
\(h(w)\le81u_0^2/\rho\), the bound
\(\|\delta b(w)-\delta b(v)\|_{\max}\le11\varepsilon\|w-v\|_{\rm g}\),
and the last two bounds in (11).

Iteration from zero therefore produces a single far generator with

\[
\boxed{
\begin{aligned}
\|w\|_*&\le8u_0/\rho,\\
e^{iw}(b_0+U_0)e^{-iw}&=b'+U',\\
\mathcal G_{b'}^*U'_E&=0,\\
\|U'\|_*&<10u_0,\\
\max_{p,I}\|b'_{p,I}-b_{0,p,I}\|_{\rm op}
&\le81u_0^2/\rho.
\end{aligned}}
\tag{14}
\]

The final internal width is less than \(\rho/48\). Extending \(e^{iw}\) by the identity on \(Q\) conjugates the complete original tuple. All buffer coordinates are carried along exactly and remain unrestricted.

## Exact moving graph

Use the scalar core reference in (1), and write

\[
G_C=\mathcal G_C|_E,
\qquad I_C=G_C^*G_C,
\qquad U_C=G_CI_C^{-1/2}.
\tag{15}
\]

Let \(H_C=\ker G_C^*\) inside the far spatial tuple space, and let \(S_C\) be the full fixed orthogonal complement of \(\operatorname{ran}U_C\), including every near and buffer coordinate. A coordinate point is
\(x=(b,z,V,\beta)\in S_C\), where \(z\in H_C\) and \(V\) is the near core field.

Define

\[
A_b=\mathcal G_b^*U_C,
\qquad
\sigma(b,z)=-A_b^{-1}\mathcal G_b^*z,
\qquad
Y_E(b,z)=z+U_C\sigma(b,z).
\tag{16}
\]

If \(\max_{p,I}\|b_{p,I}-c_{p,I}P_p\|\le e\rho\) with \(6e<1\), then

\[
s_{\min}(A_b)\ge(1-6e)\rho.
\tag{17}
\]

Indeed, \(A_C=I_C^{1/2}\) and
\(\|\mathcal G_{b-C}^*U_C\|\le6e\rho\).
Thus (16) is globally single-valued over this diagonal-background patch. It parametrizes exactly the far intrinsic normal fiber:

\[
\mathcal G_b^*Y_E(b,z)=0.
\]

The moving slice embedding is

\[
\boxed{\chi(x)=b+V+\beta+Y_E(b,z)
=x+U_C\sigma(b,z).}
\tag{18}
\]

It is independent of \(V\) and \(\beta\) except through their direct linear inclusion. Let \(J_x=D\sigma(x)\). Differentiation gives

\[
\begin{aligned}
D_z\sigma[\delta z]
&=-A_b^{-1}\mathcal G_{b-C}^*\delta z,\\
D_b\sigma[\delta b]
&=-A_b^{-1}\mathcal G_{\delta b}^*Y_E.
\end{aligned}
\tag{19}
\]

If \(M(Y_E)\le K_E\), the Hilbert–Schmidt operator norm satisfies

\[
\boxed{
\|J_x\|^2\le\alpha^2:=
\left(\frac{6e}{1-6e}\right)^2+
\left(\frac{6K_E}{\rho(1-6e)}\right)^2.}
\tag{20}
\]

For the second term, use
\(\|\mathcal G_{\delta b}^*Y_E\|_{\rm HS}
\le6K_E|\delta b|\).
The exact graph metric is

\[
q_x=(D\chi)^*D\chi=1+J_x^*J_x.
\tag{21}
\]

The near and buffer blocks are identity blocks with no cross terms, because \(J_x\) vanishes on those coordinates.

## Uniform injectivity

For the complete far threshold (1), consider

\[
\Phi(w,x)=e^{iw}\chi(x)e^{-iw},
\qquad w\in E,
\quad\|w\|_{\rm op}\le1/32.
\tag{22}
\]

Restrict the slice coordinates to

\[
\max_{p,I}\|B_{p,I}\|\le\rho/48,
\qquad
M(U)\le\rho/1000,
\qquad U=V+Y_E(b,z).
\tag{23}
\]

Then (22) is injective. Buffer coordinates can have arbitrary size.

Here is the moving-background modification of the relative-logarithm proof. Suppose two chart points coincide. Compressing first to the core gives

\[
b'+U'=e^{iu}(b+U)e^{-iu},
\qquad e^{iu}=e^{-iv}e^{iw}.
\tag{24}
\]

The relative logarithm estimates from [spectral inertia partial chart](spectral-inertia-partial-chart.md) apply because \(w,v\in E\) and their operator norms are at most \(1/32\). With \(F=E^\perp\) inside the core color space,

\[
\|u_F\|_{\rm HS}\le\frac4{25}\|u_E\|_{\rm HS},
\quad
\|u\|_{\rm HS}\le\frac{33}{25}\|u_E\|_{\rm HS},
\quad
\|u\|_{\rm op}\le\frac3{32}.
\tag{25}
\]

Mask preservation and (23) give

\[
\|\mathcal G_bu_E\|\ge\frac78\rho\|u_E\|,
\qquad
\|\mathcal G_bu_F\|\le\frac98\rho\|u_F\|,
\qquad
\mathcal G_bE\perp\mathcal G_bF.
\tag{26}
\]

The soft upper bound uses completeness of the far threshold; an omitted pair with a much larger scalar gap would invalidate it.

Let \(a=\|\mathcal G_bu_E\|\), \(k=M(U)/\rho\), and \(k'=M(U')/\rho\). Equations (25)–(26) imply

\[
\|\mathcal G_bu\|<1.022a,
\qquad
\|\mathcal G_Uu\|<9.052k\,a,
\qquad
|b'-b|\le(1.022+9.052k)a.
\tag{27}
\]

The last estimate uses the integral orbit difference and the contractive Hilbert–Schmidt diagonal projection.

Pair (24)'s difference with \(\mathcal G_bu_E\). The leading orbit term is \(a^2\). The reference exponential remainder costs at most \(0.1a^2\), and the \(U\) term costs at most \(10k a^2\). The left side is not zero because the background moves, but the two intrinsic constraints give the exact identity

\[
\left\langle\mathcal G_bu_E,(b'+U')-(b+U)\right\rangle
=\left\langle\mathcal G_{b-b'}u_E,U'\right\rangle.
\tag{28}
\]

Its magnitude is at most
\(6M(U')\|u_E\|_{\rm HS}|b-b'|<8k'a^2\).
Consequently

\[
a^2\le(0.1+10k+8k')a^2<a^2
\]

unless \(a=0\). Then (25) forces \(u=0\), and the small exponential domain gives \(w=v\). The core tuples coincide; the full equality in (22) then also gives equality of all buffer coordinates. Finally the graph parameterization (18) is one-to-one, so the original coordinate points coincide.

By (14), every row-trimmed configuration satisfying (5) lies in this ordinary chart image: its single generator has operator norm below \(1/32\), and its final core offcell width is below \(\rho/1000\). This is stronger than merely obtaining some gauge-saturated moving slice representative.

## Exact density and buffer cancellation

Let \(P_0\) be the orthogonal projection onto \(S_C\). In the body frame, write the exponential derivative as
\(A_w=\int_0^1e^{-t\operatorname{ad}(iw)}dt\), with the factor of \(i\) absorbed in the Hermitian-generator convention. The orthogonal decomposition into \(S_C\) and \(U_CE\) gives the exact block determinant

\[
\boxed{
\mathcal J(w,x)=|\det D\Phi(w,x)|
=\left|\det_E\left[
(U_C^*-J_xP_0)\mathcal G_{\chi(x)}A_w|_E
\right]\right|.}
\tag{29}
\]

The slice-coordinate columns have blocks \((1,J_x)\). Eliminating their contribution from the gauge columns gives (29). Equivalently, the graph volume
\(\det(1+J_x^*J_x)^{1/2}\)
cancels the normal-frame normalization
\(\det(1+J_xJ_x^*)^{-1/2}\).
No extra graph-volume factor should be multiplied into (29).

Every normal covector in (29) is supported on the core, and \(J_x\) vanishes on buffer coordinates. The buffer component of \(\mathcal G_{\chi(x)}A_w\) is therefore annihilated. The exact Jacobian is independent of the buffer amplitude, even though those buffer orbit vectors are generally nonzero.

One can also verify (29) by the defining constraint. Put
\(\mathcal F(X)=\mathcal G_{\operatorname{diag}_{\rm cell}(PXP)}^*X_E\).
At a slice point,

\[
d\mathcal F_X=A_b(U_C^*-J_xP_0),
\]

so
\(\mathcal J=|\det A_b|^{-1}|\det[d\mathcal F_X\mathcal G_XA_w|_E]|\).
This formula also shows directly why near and buffer fields are retained instead of being incorrectly included in the intrinsic background.

For a quantitative nonsingularity bound, normalize (29) by

\[
\mathcal B_w(x)=I_C^{-1/2}
(U_C^*-J_xP_0)\mathcal G_{\chi(x)}A_w|_E.
\tag{30}
\]

The scalar center obeys
\(I_C^{-1/2}U_C^*\mathcal G_C=P_E\) and
\(J_xP_0\mathcal G_C=0\).
The latter identity holds because omitted center orbit directions lie in retained offcell masks, on which \(J_x\) vanishes. Therefore, if \(M(U)\le K\),

\[
\boxed{
\|\mathcal B_w-1_E\|
\le\delta+6\sqrt{1+\alpha^2}\,(e+K/\rho)=:\zeta,
\qquad \delta=\|w\|_{\rm op}.}
\tag{31}
\]

Under \(e\le1/48\), \(K,K_E\le\rho/1000\), and \(\delta\le1/32\), one has \(\zeta<0.17\). A row bound \(\|U\|_*\le\rho/1000\) ensures both operator-norm bounds, because far masking is contractive in the row norm. Thus

\[
\mathcal J(w,x)=\det(I_C)^{1/2}\det\mathcal B_w(x)>0,
\tag{32}
\]

with singular values of \(\mathcal B_w\) between \(1-\zeta\) and \(1+\zeta\). No largest-center-gap factor and no buffer norm occur.

For a fixed smooth group-coordinate weight \(a(w)^2\), the exact integrated slice density is

\[
j(x)=\int a(w)^2\mathcal J(w,x)\,dw.
\tag{33}
\]

Its role in orbit-averaged physical localization is exactly as in [partial root Coulomb slice](partial-root-coulomb-slice.md), now using the nonlinear graph coordinate \(x\).

## Physical kinetic form

Keep the original fixed fermion module and any auxiliary gauge representation. Let \(Q_E^{\rm tot}\) include their complete projected gauge generators. No fermion frame has been rotated or truncated.

At a slice point write

\[
T_x=D\chi=1+U_CJ_x,
\qquad q_x=T_x^*T_x=1+J_x^*J_x,
\]

and choose the orthonormal normal frame

\[
N_x=(U_C-P_0J_x^*)(1+J_xJ_x^*)^{-1/2}.
\tag{34}
\]

For \(f(x)=\Psi(\chi(x))\), the exact orthogonal gradient decomposition is

\[
p_{\rm amb}f=T_xq_x^{-1}p_xf+N_x\xi_f,
\qquad
\boxed{|p_{\rm amb}f|^2
=(p_xf)^*q_x^{-1}(p_xf)+|\xi_f|^2.}
\tag{35}
\]

Gauss' law determines the second term through

\[
(\mathcal G_X|_E)^*N_x\xi_f
=-(\mathcal G_X|_E)^*T_xq_x^{-1}p_xf
-Q_E^{\rm tot}f.
\tag{36}
\]

The coefficient is invertible by (31). The right side includes momenta in all retained coordinates, including arbitrarily large buffer-orbital couplings. Its fermionic and auxiliary charges are not replaced by separate neutral-sector conditions. Dropping \(|\xi_f|^2\) drops one complete positive square, with its coefficient order intact.

For compactly supported chart functions, the resulting local lower kinetic form is

\[
\frac1{2N}\int j(x)
\langle\nabla f,q_x^{-1}\nabla f\rangle\,dx
\ge\frac1{2N(1+\alpha^2)}\int j(x)|\nabla f|^2dx.
\tag{37}
\]

Keeping the metric rather than making the last comparison retains the actual intrinsic far-fiber geometry. At fixed \(b\), the far coordinate is precisely \(\ker\mathcal G_b^*\) with its induced metric. Slow dependence of that fiber is present in \(J_x\) and the full normal momentum square.

After the exact scalar change \(\psi=\sqrt j\,f\), the metric kinetic form has differential part
\(-\operatorname{div}(q_x^{-1}\nabla)/(2N)\)
and scalar correction

\[
\boxed{
\frac1{2N\sqrt j}\operatorname{div}
\big(q_x^{-1}\nabla\sqrt j\big).}
\tag{38}
\]

Both \(j\) and \(q_x\) are independent of buffer coordinates. The original multiplication potential and complete Yukawa operator are unchanged.

## Remaining analytic requirement

The local geometric gap is now closed for the row-trimmed core: one far exponential reaches the moving slice, the chart is injective, its density is explicit and positive, and the complete physical kinetic form is known. These assertions do not use a weak-pair subgroup or a tensor-product decomposition.

Several estimates still require separate work:

* The density matrix in (30) is not affine in \(x\); \(\sigma\) and \(J_x\) depend rationally on \(b\). The affine-determinant half-density bound from the fixed slice cannot simply be reused for (38).
* A global physical comparison still requires a quantitative orbit-averaged chart normalization and localization budget. The invariant outer operator-tube IMS estimate does not itself bound that inner chart normalization.
* Near and buffer interactions, their fermionic couplings, and shared residual Gauss constraints remain in the full Hamiltonian. The intrinsic far background is \(b\), not a background enlarged by all retained offblock fields.
* A further change to an orthonormal moving fermion or fast-mode frame must retain its additional connection. No such change was made in (35)–(38).

The arbitrary buffer field therefore causes no local determinant obstruction. The unresolved transfer is analytic: the moving scalar correction, chart normalization, and interacting heat estimate with all retained fields present.
