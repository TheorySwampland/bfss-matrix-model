# SU(4) pair splitting current match

Date: 2026-10-25. Batch: 097. Status: on the literal commuting \(211\to1111\) relative boundary, the current of the complete physical SU(2) child matches the regular four-center current through the actual inner fast embedding, with a positive-weight error on the supplied global coupled family. This proves a local inter-product current cancellation and its selected positive-source response. In the continuous scattering representation the comparison is \(W_\pm^*T\), with its actual point and fast Gram defects; it is not the identity. The construction does not yet select the whole global field through every collision end. The unit [entry](../ENTRY.md) was reread in full, and the current status was read.

## Supplied field and boundary

Use the same nonreal global field and full residual equation as [global fine frame deficit](su4-global-fine-frame-deficit.md):

\[
(H_4-z)u=F=Ar_a+I_{\rm phys}r_s,
\qquad
\|u\|_{\mathcal D_{4,-1}}+\|F\|_{\mathcal Y_{4,\sigma}}
\le CN,
\qquad \tfrac12<\sigma<1.
\tag{1}
\]

The norm \(N\) is the unchanged coupled norm, including the full source metric and both global residuals. The original proper, probe and source Gram entries remain. The already selected positive old-residual term is not changed.

Let \(J_o\) be the actual \(211\) outer section. Its coefficient space has
\[
K=H_2+T_{18},\qquad q=1-P_2^+.
\]
Consider precisely the portion of the original homogeneous padding current whose derivative support obeys

\[
c_0R\le |B_2|\le c_1R,
\qquad |(x,y)|\asymp R,
\qquad c_1\ll g,
\tag{2}
\]

where \(gR\) is the original external center-separation margin. The constants, including the small but strictly positive \(c_0\), are fixed. Write its literal child/center multiplier as \(\Omega(B_2,x,y)\). For the deficit in the preceding note this is the corresponding part of \(\pi^2\), with its original scalar-current decomposition. An angular current elsewhere is not included merely because its derivative is homogeneous.

The original child low-potential partition separates (2) into its scalar fast tube and a coercive companion. In the tube, the child has the actual scalar center \(b\in\mathbb R^9\), with \(|b|\asymp R\), and a fixed-width normal coordinate. The resulting four scalar centers have six pairwise distances bounded between positive fixed multiples of \(R\): the split pair has distance comparable to \(c_0R\), and the other distances retain the margin \((g-Cc_1)R\). Outside that fixed inner tube the child quartic, and hence the physical quartic on the admitted outer tube, is at least \(cR^2\). Those pieces are the original coercive companions and use (1), not a free Cartan approximation.

This is the regular common-refinement patch supplied by [fixed-rank cluster cover](fixed-rank-cluster-cover.md). It makes every root frequency comparable with \(R\) on the stated transition; it makes no assertion when \(|B_2|/R\to0\).

## Actual common scalar extraction

Let \(T\) be the original normalized SU(2) scalar fast embedding, with its physical half-density, fixed even fast cutoff and original fixed inner cutoff. On (2) the inner cutoff is on its plateau. All local projection identities below are on that plateau; its global extension retains the inner cut Gram. Keep the spectator identity and use the exact mass-normalized Jacobi map and Cartan Clifford identification. The scalar product is

\[
K_0=T_b+T_x+T_y=-\tfrac12\Delta_{\mathbb R^{27}},
\qquad J_n=J_oT,
\qquad J_r=J_{1111}.
\tag{3}
\]

The variable \(b\) in (3) is the physical Cartan coordinate of the inner normal chart. It is not a position coordinate obtained by applying a wave operator.

At the common commuting base, both embeddings contain exactly the same six root vacua. The positive-overlap phases, positive densities and even root factors agree after the exact linear quotient-coordinate map. The finite-rank construction in [regular chart graph comparison](regular-chart-graph-comparison.md) applies to these six factors: after that exact map, the remaining scalar displacement is \(O(|Z|^2/R)\), while the density and Clifford-frame corrections are \(O(|Z|/R)\). The Gaussian moments are \(\||Z|^mJ_r\|\le C_mR^{-m/2}\). Consequently

\[
\boxed{
\|(J_n^*-J_r^*)v\|
+\|(J_n-J_r)h\|
\le CR^{-3/2}
\bigl(\|v\|_{\mathcal D_4}+\|h\|_{H^1}\bigr)
}
\tag{4}
\]

with the two estimates understood on their respective inputs. The physical kinetic loss \(R^{1/2}\|v\|\) is included in the first estimate. No small form-to-form norm for a coordinate translation is asserted. The normal and parameter jet argument is unchanged by the finite number of roots, and all six roots have the same fixed-scale bounds on (2).

Use the already admitted physical localizers equal to one near this current and its entire section kernels. In the formulas below their placement is retained in the definitions of the local fields; transport differences of a physical multiplier and its base value stay in the current remainder. Put

\[
a=J_o^*\zeta u,
\qquad b_n=T^*a,
\qquad b_r=J_r^*\zeta u,
\qquad g_i=(1-TT^*)a.
\tag{5}
\]

Thus \(a=Tb_n+g_i\) exactly on the padded inner domain. All child spectral branches remain in this equality. The common direct scalar coefficient is \(b_r\), extracted from the same \(u\), rather than independently selected regular data.

The direct regular fast component \((1-J_rJ_r^*)\zeta u\) has the \(\mathcal H_{1/2}\) bound supplied by [coupled fast source gain](su4-coupled-fast-source-gain.md). The exact identity

\[
g_i
=(1-TT^*)J_o^*(1-J_rJ_r^*)\zeta u
+(1-TT^*)J_o^*(J_r-J_n)b_r
\tag{6}
\]

then uses (4) and the critical graph of \(b_r\) to give

\[
\boxed{
\|g_i\|_{\mathcal H_{1/2}}
+\|b_n-b_r\|_{L^2_{1/2}}
\le CN.
}
\tag{7}
\]

These weights are total weights on the comparable transition. They follow from the full physical source equation, the actual regular fast gap and the actual coordinate comparison. They do not require a ground-state expansion or a bound on a child spectral projection. Any original bounded-gradient gate terms used to localize (6) have their stronger positive-source estimate from the same coupled-fast calculation.

## Literal current comparison

Pull the original multiplier back only to the physical scalar base of the inner chart:
\[
\omega(b,x,y)=\Omega(B_2(b,0),x,y).
\]
Both its angular dependence and its relative-radius dependence are retained. The actual normal-contact calculation gives

\[
\begin{aligned}
[K,\Omega]T-T[K_0,\omega]&=\mathcal R_\Omega,\\
\mathcal R_\Omega &: H^1_{-1}\longrightarrow\mathcal Y_1,\\
[K,\Omega](1-TT^*)&:\mathcal H_{1/2}\longrightarrow\mathcal Y_{3/2}.
\end{aligned}
\tag{8}
\]

The first identity uses the full physical SU(2) kinetic current. Gauge invariance makes the first normal derivative of its scalar multiplier zero at the base. Its deviation is \(O(R^{-2}|Z_i|^2)\); normal current coefficients have size \(O(R^{-2}|Z_i|)\). Applying a normal derivative to the normalized section costs \(\||Z_i|\nabla_{Z_i}T\|=O(1)\), while a slow derivative of the section costs \(R^{-1}\). Thus the retained transport remainder has annular size \(O(R^{-2})\) from the scalar first graph to Hilbert space, with smaller first-derivative terms. This is the scalar instance of the literal calculation in [coherent retained neck source](su4-coherent-retained-neck-source.md), equation (11), now on the actual inner pair boundary.

The last line of (8) is its genuine-fast form-dual current estimate. The physical source includes the original outer lift, whose weighted form maps preserve the displayed total placements. It does not identify an unpenalized child state with this inner fast complement.

Since the common scalar graph controls every derivative, the scalar current also has
\[
[K_0,\omega]:L^2_b\longrightarrow H^{-1}_{b+1}.
\]
Using (5) before estimating therefore gives the exact matching identity

\[
\boxed{
\begin{aligned}
\mathcal J_{\rm match}
&:=q[K,\Omega]a-qT[K_0,\omega]b_r\\
&=q\mathcal R_\Omega b_n
+qT[K_0,\omega](b_n-b_r)
+q[K,\Omega]g_i.
\end{aligned}
}
\tag{9}
\]

Equation (9) is the homogeneous current identity. Restoring the complete original current adds its literal \(\mathcal J_{\rm gate/core}\), including physical/base-cut transport companions not already in \(\mathcal R_\Omega\). These have their stated stronger source placement, and are zero for a piece having no such companion. No cap is commuted through a physical cutoff or through a resolvent in this identity.

Equations (1), (7), (8) prove

\[
\boxed{
\|\mathcal J_{\rm match}\|_{\mathcal Y_1}\le CN.
}
\tag{10}
\]

The coefficient-difference and inner-fast terms have the stronger weight \(3/2\). The retained transport remainder only needs weight one. The finite original positive projection \(P_2^+\) preserves these graphs and remains in its displayed order. In particular (9) retains its current cross entries; it does not commute \(q\) through \(T\) or \(\Omega\).

This is a current estimate for the actual coupled family. An arbitrary critical coefficient in the full SU(2) product would not have (7). The ordinary scalar current itself has not acquired a positive source exponent from a critical input.

## Paired selected response

The unchanged unpenalized product resolvent therefore gives

\[
\boxed{
\left\|R_q(z)
\bigl(q[K,\Omega]a-qT[K_0,\omega]b_r\bigr)
\right\|_{\mathcal V_{-t}}
\le C_tN,
\qquad \tfrac12<t<1.
}
\tag{11}
\]

The same bound holds after adding the original gate/core companions described after (9). The positive-source operator has its established same-side boundary realization; convergence of the varying matched source is required in its stated source topology before claiming a strong limit. No strong convergence follows just from a weak critical bound.

The negative term in (9) is exactly the regular-side companion: on this common patch \([K_0,1-\omega]=-[K_0,\omega]\). For a full original squared family, both ordered current families and their signed IMS terms are retained before using this identity. Their leading pieces cancel in the common scalar output as in (4) of the preceding frame-deficit note. If only the original isolated padding equation is used, its regular-side term remains and is not silently added as zero.

Equivalently, (11) gives the actual boundary-response reduction

\[
R_q(z)q[K,\Omega]a
=R_q(z)qT[K_0,\omega]b_r
+R_q(z)\mathcal J_{\rm match}.
\tag{12}
\]

The last term is controlled. The first term is the unchanged regular current transported through the actual inner embedding. Formula (12) locates the required companion in a concrete physical map; it does not by itself bound the first term.

## Scattering-conjugated geometric operator

Let \(W_\pm\) be the accepted complete physical SU(2) continuous wave operator. Put
\[
\mathbb W_\pm=W_\pm\otimes1_{x,y},
\qquad P_c=\mathbb W_\pm\mathbb W_\pm^*,
\qquad \widehat a=\mathbb W_\pm^*a,
\qquad \mathcal C_\pm=\mathbb W_\pm^*T.
\]
The actual comparison \(\mathcal C_\pm\) is bounded on the unweighted scalar Hilbert and first graphs, by charge intertwining and the physical section graph bounds. It commutes with every outer position weight. Its exact Grams are

\[
\boxed{
\mathcal C_\pm^*\mathcal C_\pm=T^*P_cT,
\qquad
\mathcal C_\pm\mathcal C_\pm^*
=\mathbb W_\pm^*TT^*\mathbb W_\pm.
}
\tag{13}
\]

Neither is set to one. The first contains the entire physical point complement; the second contains the actual cut fast factor. Globally \(TT^*\) includes the inner cutoff and is not asserted to be a projection. These are not source-coordinate coisometries, and they do not replace the original source metric.

On the nonreal cores, applying \(\mathbb W_\pm^*\) to (9) gives the exact geometric-current relation

\[
\boxed{
\begin{aligned}
&[K_0,\mathbb W_\pm^*\Omega\mathbb W_\pm]\widehat a
+\mathbb W_\pm^*[K,\Omega](1-P_c)a
-\mathcal C_\pm[K_0,\omega]b_r\\
&\hspace{25mm}=\mathbb W_\pm^*\mathcal J_{\rm match}.
\end{aligned}
}
\tag{14}
\]

Here \(\mathbb W_\pm^*q=\mathbb W_\pm^*\). Formula (14) keeps the original point/continuous cross current explicitly. It compares the full scattering-conjugated physical cutoff with the actual regular current through \(\mathcal C_\pm\); it never replaces \(\mathbb W_\pm^*\Omega\mathbb W_\pm\) by multiplication by \(\omega\).

Before scattering conjugation the homogeneous remainder in (9) is supported where physical child and outer radii are comparable. Its positive total source norm consequently also gives a positive outer source norm. Charge intertwining and exact commutation with the outer weight show

\[
\|\mathbb W_\pm^*\mathcal J_{\rm match}\|_{\mathcal Y^{\rm out}_1}
\le CN,
\qquad r_{\rm out}=\langle x,y\rangle.
\tag{15}
\]

The finite positive projection in (9) does not affect this assertion, since it commutes with the outer weight and is bounded on the unweighted graph. The original gate/core pieces have the same or stronger outer placement. Equation (15) is not a positive *total free-position* estimate: the wave operator can spread the child coordinate. Thus it does not justify applying a total-position free LAP to an arbitrary transformed source. The physical paired response (11) already has the needed positive total source bound without making that inference.

## Nearest-pair overlap and remaining equation

A change of nearest pair passes through the original regular rows. The fixed cover's refinement-chain property does not require two incomparable \(211\) rows to be simultaneously active at a commuting point. Each admitted nested-to-regular passage contains the same six root factors as its direct regular chart. The scalar chart maps differ by the exact orthogonal Jacobi transformation and graded Cartan frame transformation. On any shared padded regular domain, (4) and (7) compare the coefficients extracted from the same \(u\). Multiplying their Hilbert difference by a scalar current of size \(R^{-1}\) gives a form-dual source of size \(R^{-5/2}\), and the physical current-transport terms have size \(R^{-2}\). Thus the finite original family cancels the local change-of-description current through the regular rows with positive source weight. All active frame copies and scalar IMS terms must be included. No overlap absent from the original cover, or equality between independently selected wave representations for different pairs, is postulated.

The new result closes the local retained switching current on the actual pair-splitting frontier, including its genuine inner-fast part. The original isolated response in (12) is still coupled to the regular coefficient \(b_r\) and hence to its other collision boundaries. The existing local comparison has not supplied one selected inverse for that entire joined equation.

The distinction can be seen in the actual scattering comparison itself:

\[
K_0\mathcal C_\pm-\mathcal C_\pm K_0
=\mathbb W_\pm^*(KT-TK_0).
\tag{16}
\]

On the transition (2), the differentiated embedding and current terms are controlled by the preceding estimates. Globally, \(KT-TK_0\) still includes the fixed inner SU(2) cutoff and complete physical fast coupling. The fixed child core persists while the outer variables tend to infinity. It cannot be assigned an outer decay power by (2), and \(\mathcal C_\pm\) cannot be declared a global unitary intertwiner. Incoming and outgoing choices also retain the physical scattering operator.

The companion [padding point and continuous separation](su4-padding-point-continuous-separation.md) proves positive placement for both ground-current corners using only the established moments below \(5/2\), retains the finite positive point corners, and controls all higher points together with the high continuum by a true child-energy gap. With its literal low continuous filter \(L_c\), equations (9) and that separation give the sharper combined reduction

\[
\boxed{
L_c[K,\Omega]L_c a-L_cT[K_0,\omega]b_r
=\mathcal E_c,\qquad
\|\mathcal E_c\|_{\mathcal Y_\sigma}\le CN.
}
\tag{17}
\]

Indeed apply \(L_c\) to (9), use \(L_cq=L_c\), and subtract its already controlled ground, finite-positive and high-input currents in their original order. In the scattering representation the remaining principal is therefore the filtered \(\ell(T_b)\mathcal C_\pm[K_0,\omega]b_r\), with the physical geometric conjugate still on the other side. All point/continuous entries have been accounted for; the unresolved term is the actual regular coefficient's coupled propagation.

Consequently the paired current has a regular selected response, while a regular selected bound for the entire global extraction still requires the coupled regular coefficient across all its collision ends, with the maps (13), (16) and the original point cross entries retained. This is the exact remaining propagation step after the local current matching, not an independent homogeneous example or a claim of a global free-coordinate replacement.
