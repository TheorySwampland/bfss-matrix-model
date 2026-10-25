# SU(3) shrinking valley chart join

Date: 2026-10-25. Batch: 102. Status: a quantitative join of the actual original coarse chart geometry on the shrinking low-commutator region, including the full coordinate, density and Clifford transition. The [entry](../ENTRY.md) was read in full. This uses the established foot and overlap estimates without repeating their cover construction. No propagation or radiation bound is asserted.

## Region and actual chart

Use the notation of the [physical cover](su3-numerical-physical-cover.md), with \(\epsilon=2^{-12}\), \(a=\epsilon^2/8=2^{-27}\), \(\rho=|X|\), \(\kappa^2=2V\), and \(q=\kappa/\rho\). Fix the parameters from the [coercive observation reduction](su3-coercive-observation-return.md), but state the geometric result on the larger, height-independent small-commutator region:

\[
p=1+M\ge1,\qquad R_0=2^{800}p,\qquad
a_M=2^{-388}\sqrt{\frac{\log(2p)}p},
\qquad \rho\ge R_0,\quad 0\le q\le2^{-100}.
\tag{1}
\]

Since \(a_M<2^{-388}\), this includes both \(q<a_M\) and the padded valley \(q<3a_M\). All bounds below keep the displayed \(q\) dependence.

On an active binary row write \(X=C+B+Y\), \(r=|C|\), \(b=|B|<\epsilon r/2\), and \(y=|Y|<1\). Its actual normal equation is \(L_{C+B}^*Y=0\), where \(L_S^*Y=\sum_i[S_i,Y_i]\). On an active regular row write \(X=A_{\rm d}+n\), \(d=|n|<1\), with \(m_{A_{\rm d}}>\sqrt a\,|A_{\rm d}|\). Both feet are the intrinsic maps of the [binary foot](su3-numerical-binary-normal-foot.md) and [regular foot](su3-numerical-regular-normal-foot.md). Their slow radii exceed \(\rho/2\).

Every active binary and regular row, respectively, satisfies

\[
\boxed{\quad y\le2q,\qquad d\le2^{16}q.\quad}
\tag{2}
\]

These are bounds on every such actual chart, rather than on only one pinching representative. They imply that all original coarse fast gates, and the corresponding fast profiles through radius \(1/2\), are identically one wherever their rows meet (1). Their fast-profile derivatives have empty intersection with this region.

To prove the binary assertion, the external block of the commutator tuple is exactly \(J_{C+B}Y\); the terms \(\mathcal F(C+B)\) and \(\mathcal F(Y)\) are block diagonal. The scalar center has external gap \(\sqrt{3/2}\,r\). The scalar wedge identity, true normality, and \(\|J_BY\|\le2by\) give

\[
\begin{aligned}
\|J_CY\|^2
&=\tfrac32r^2y^2-\|L_C^*Y\|^2,
&\|L_C^*Y\|=\|L_B^*Y\|&\le\sqrt2\,by,\\
\kappa\ge\|J_{C+B}Y\|
&\ge\bigl(\sqrt{\tfrac32r^2-2b^2}-2b\bigr)y
\ge ry .
\end{aligned}
\tag{3}
\]

The last inequality holds already for \(b\le\epsilon r\). Thus the child in the normal equation has not been replaced by its scalar part. For the regular assertion, the exact expansion \(\mathcal F(A_{\rm d}+n)=J_{A_{\rm d}}n+\mathcal F(n)\) gives \(\kappa\ge(m_{A_{\rm d}}-d)d\). On the active tube \(d\le m_{A_{\rm d}}/8\), so \(d\le2\kappa/m_{A_{\rm d}}\le4q/\sqrt a<2^{16}q\).

## Child on the actual intersection

Suppose both coarse rows are active. Since \(C\) is commuting with minimum joint gap zero, the global commuting gap-stability estimate gives
\[
m_{A_{\rm d}}\le\sqrt2\,|A_{\rm d}-C|
\le\sqrt2(d+b+y).
\]
Also \(|A_{\rm d}|\ge(31/32)\rho\). Combining this with (2) and (1) yields \(b\ge\epsilon\rho/8\), hence \(b\ge\epsilon r/8\).

Use the exact SU(2) principal-axis decomposition of the full child, \(B=B_0+Z\), and write \(\ell=|B_0|\), \(z=|Z|\). If \(\lambda_1\ge\lambda_2\ge\lambda_3\) are the eigenvalues of its \(3\times3\) color Gram matrix, then \(\ell^2=\lambda_1\), \(z^2=\lambda_2+\lambda_3\), and \(b^2=\ell^2+z^2\). The [principal-axis identity](su2-balanced-chart.md) and the block-diagonal commutator equation imply

\[
\kappa_B^2
=2(\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_2\lambda_3)
\ge b^2z^2,\qquad
\kappa_B\le\kappa+y^2\le2\kappa.
\tag{4}
\]

Consequently the principal color line is simple on this intersection, and

\[
\boxed{
\frac{\epsilon r}{8}\le b<\frac{\epsilon r}{2},\qquad
z\le2^{17}q,\qquad
s:=z+y\le2^{18}q,\qquad
2^{-16}r\le\ell<\frac{\epsilon r}{2}.
}
\tag{5}
\]

Indeed \(z\le2\kappa/b\le16\epsilon^{-1}\kappa/r\le2^{17}q\); the enormous radius margin in (1) gives \(z<b/2\) and \(\ell\ge b/2\). The inner decomposition here is an exact coordinate decomposition of \(B\). It does not extract an inner vacuum, discard its orthogonal complement, or restrict its point or continuous spectrum.

## Scaled actual transition

Set \(\delta_*=2^{-17}\). Equation (5) lies in the fixed overlap of the [numerical extraction note](su3-numerical-overlap-extraction.md). Its geometric onset \(r\ge2^{30}\delta_*^{-4}\), and even its larger annular extraction onset, are satisfied by (1). Work in one of its common padded coordinate patches; no global frame choice is made.

Write the nested commuting base as \(A=C+B_0\), and let \(\Phi(A,v)=(A',v')\) be the actual transition to the direct true-normal coordinates, with the prescribed full fermionic gauge action \(\mathcal U_F(e^\xi)\). The accepted bilinear normal defect and transition formulas, now evaluated using (5), give

\[
\boxed{
\begin{aligned}
|\xi|&\le2^{54}\frac{q^2}{r^2},
&|A'-A|&\le2^{73}\frac{q^3}{r^2},\\
|\Phi-\mathrm{id}|&\le2^{76}\frac{q^2}{r},
&\|D\Phi-I\|&\le2^{102}\frac q r,\\
\bigl|\sqrt{\operatorname{Jac}\Phi}-1\bigr|
&\le2^{80}\frac{q^2}{r^2},
&\|\mathcal U_F(e^\xi)-I\|&\le2^{59}\frac{q^2}{r^2}.
\end{aligned}}
\tag{6}
\]

For example, the original bounds are \(3zy/(\delta_*^2r^2)\), \(5zys/(\delta_*^2r^2)\), \(64\delta_*^{-2}s^2/r\), \(2^{16}\delta_*^{-4}s/r\), and \(1024s^2/(\delta_*^2r^2)\), respectively. The Clifford estimate uses the full-module generator bound 28. Thus every factor in (6) concerns the actual moving-base, density and gauge transition. There is no fixed linear shear in these true-normal descriptions.

The original raw shape weights also become complementary to quadratic order. Let \(\phi_b(X)\) and \(\phi_r(A_{\rm d})\) denote the two raw coarse weights before the already fixed normalization. Then on the intersection,

\[
\boxed{\quad
|\phi_b(X)+\phi_r(A_{\rm d})-1|
\le2^{66}\frac{q^2}{r^2}.
\quad}
\tag{7}
\]

To see this, at the nested commuting tuple \(A\) the two external root ratios are well above \(2a\), so the regular product is the sole inner-root switch. Its argument uses \(2\ell^2/(r^2+\ell^2)\), whereas the binary switch uses \(2b^2/(r^2+b^2)\). Their difference is at most \(2z^2/r^2\). Since \(|\theta'|\le3\), the resulting weight error is at most \(6a^{-1}z^2/r^2\le2^{64}q^2/r^2\). Moving from \(A\) to \(A'\) adds at most \(2^{33}r^{-1}|A'-A|\le2^{106}q^3/r^3\). The short commuting segment retains the same root margins; this follows directly from (6). Equation (1) absorbs the latter term into the stated bound. Gauge invariance identifies \(\phi_r(A')=\phi_r(A_{\rm d})\). This proves a new shape-matching estimate and does not recompute a denominator floor.

## Full coordinate comparison

Let \(R<r<5R\), \(0<q_0\le2^{-100}\), and restrict the output to the part \(\Omega_{q_0}\) of this patch with \(q\le q_0\). In the common flat coordinate representation the exact physical transition is

\[
(Uv)(A,v_f)
=\sqrt{\operatorname{Jac}\Phi(A,v_f)}\,
\mathcal U_F(e^{\xi(A,v_f)})\,v\bigl(\Phi(A,v_f)\bigr).
\tag{8}
\]

For a smooth full-Clifford coefficient \(v\) on the common padded patch \(\mathcal P\), the segment argument for \(\Phi_t=\mathrm{id}+t(\Phi-\mathrm{id})\) gives

\[
\boxed{
\|\mathbf1_{\Omega_{q_0}}(U-I)v\|
\le2^{84}q_0^2
\left(R^{-1}\|\nabla v\|_{\mathcal P}
+R^{-2}\|v\|_{\mathcal P}\right).
}
\tag{9}
\]

The accepted intermediate Jacobians lie between \(1/2\) and 2. Integrating \((\Phi-\mathrm{id})\cdot\nabla v(\Phi_t)\) therefore costs at most \(2\sup_{\Omega_{q_0}}|\Phi-\mathrm{id}|\,\|\nabla v\|_{\mathcal P}\); the density and Clifford terms are supplied by (6). The padding includes these short interpolation segments. The estimate extends by closure to the displayed first-order domain and makes no unrestricted \(L^2\) translation claim.

For the flat representative of an actual physical form input \(u\) supported in the padded annulus, the established physical gradient comparison is \(\|\nabla v\|\le64(q_{H_3}[u]^{1/2}+\sqrt R\|u\|)\). Thus (9) also gives

\[
\|\mathbf1_{\Omega_{q_0}}(U-I)v\|
\le2^{91}q_0^2
\left(R^{-1}q_{H_3}[u]^{1/2}+R^{-1/2}\|u\|\right).
\tag{10}
\]

The right side retains the full physical form norm. It is a comparison of the complete coordinate representations; it is not a claim that the full child equals its nested vacuum component. At \(q_0=a_M\), its coefficient contains the explicit gain \(a_M^2=2^{-776}\log(2p)/p\). The padded choice \(q_0=3a_M\) multiplies this gain by exactly 9. The shape current itself can remain nonzero where the two coarse weights vary; only the fast-profile current vanishes by (2) and (5).

## Remaining binary interior

The conclusion (5) uses simultaneous regular activity. The low-commutator region alone does not impose any small absolute child normal width. To demonstrate this within the same physical geometry, choose orthonormal SU(2) color generators \(t_1,t_2\), take

\[
C_9=rH(P),\qquad B_1=t\,t_1,\qquad B_2=t\,t_2,
\qquad Y=0,\qquad t^2=\frac{a_Mr}{4},
\qquad r\ge R_0,
\tag{11}
\]

with all other components zero. Then

\[
\rho^2=r^2+2t^2,\qquad
\kappa=\sqrt2\,t^2,\qquad
q\le\frac{a_M}{2\sqrt2}<a_M,\qquad
b=\sqrt2\,t,\qquad z=t.
\tag{12}
\]

The tuple is exactly in the binary slow manifold, with \(b/r\) far below the original binary plateau threshold. Its child has two equal top singular values and its distance to the child commuting cone is \(t\), which grows like \(\sqrt{a_Mr}\). The binary raw weight is one. No regular row can be active: otherwise its commuting foot within distance one would obey \(m_{A_{\rm d}}\le\sqrt2(b+1)\), contradicting \(m_{A_{\rm d}}>\sqrt a\,|A_{\rm d}|\) at the displayed radii. This is an actual configuration family, not a spectral or propagating state.

Equations (2), (5)–(10) quantify the common geometry and full coordinate mismatch exactly where the original binary and regular rows meet. Equation (12) explains why the complementary binary region still carries the complete child. Its coherent source transition and propagation must retain that child and both source currents; the shrinking commutator cutoff by itself supplies neither radiation coverage nor an observation inverse.
