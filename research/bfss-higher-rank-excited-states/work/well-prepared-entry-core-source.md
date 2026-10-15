# Well-prepared entry and compact core source

Date: 2026-10-16. Batch: 051. Status: an actual compact source construction removes the inner transfer and complete entry-current errors from the shrinking-height residual budget, while retaining a uniform centered physical graph norm under the finite preparation specified below. A source-specific weighted commutator improves the required graph estimate. The separate bulk and entry-compatibility requirements stated below have now been supplied by [the target-height compact-core response](target-height-compact-core-response.md), which proves the resulting height-$h^{2/3}$ response. The present note records the source and current part of that construction. The unit [ENTRY](../ENTRY.md) was read in full.

The starting point is the height-independent source and signed physical resolvent inequality of [shrinking-height correlated source](shrinking-height-correlated-source.md). The two new companion calculations are [core-supported source absorption](core-supported-source-absorption.md) and [the resummed entry graph](resummed-entry-source-graph.md). The source below is explicitly changed inside the shrinking core. It does not preserve a previous source merely by estimating a small norm difference near the real axis.

## Source and preparation

Set

$$
\varepsilon=h^{1/3},\qquad E=\varepsilon^{-4},\qquad
T_h=E(P_h-1),\qquad L=h^{-1/24}.
\tag{1}
$$

The entry radius in the unit-energy physical chart is $r_0=\varepsilon L=h^{7/24}$. Fix the real offset $x$ before choosing any imaginary height. Let $u_{x,N}$ be a terminally corrected outgoing normal packet and put $f_{x,N}=(K-x)u_{x,N}$. The required finite normal assumptions are

$$
u_{x,N},f_{x,N},Kf_{x,N}\in L^2,
\qquad \mathsf S_m(f_{x,N})\le C_m\quad(0\le m\le m_*),
\tag{2}
$$

together with the fixed differentiated seminorms appearing in the entry calculations. Here $m_*\ge8$ is a fixed finite index large enough for the chosen Hadamard factorization; the index $m_*=16$ covers the displayed remainder calculation. The actual [finite terminal construction](finite-terminal-normal-packet.md), with $N=24$, supplies these conditions and the required source graphs. The batch-050 one-correction source already supplies the basic centered graph, while the higher correction supplies the weighted source seminorms used here. The outgoing flux remains the common strictly positive selected flux of the original packet.

Use the exact periodic weight-four preparation and one further compact periodic unitary that averages the complete weighted-five symbol. Denote this physical transfer by $I_h^{(5)}$. It includes the full finite Clifford coefficient and the fixed ordinary representation; no matrix eigenprojection is taken. Define

$$
p_h=I_h^{(5)}(\chi_Lu_{x,N}),\qquad
G_{0,h}=I_h^{(5)}(\chi_Lf_{x,N}).
\tag{3}
$$

Let $J_{{\rm in},h}$ be the exact entry current of the newly prepared physical tube. Its boundary preparation retains the same first terminal correction and the first two mixed-cubic interactions as $u_{x,N}$. It may use its full periodic micromotion at entry: an artificial homogeneous fast-angle transient is not imposed to restore an older boundary value. Define the source by the exact physical difference

$$
\boxed{G_h=(T_h-x)p_h-J_{{\rm in},h}.}
\tag{4}
$$

Both terms in (4) are microlocal at $r\lesssim\varepsilon L$. The following estimates establish that their large cutoff currents cancel in the required graph norm. Estimating the two terms separately would miss that cancellation.

## Source-specific centered transfer

After the exact weight-four preparation, the complete chart operator has the form

$$
\widehat T_h^{(4)}
=\varepsilon^{-1}D_\theta+K
+\varepsilon R_5(\theta)+\varepsilon^2R_6(\theta)+\cdots.
\tag{5}
$$

Here the subscripts are actual weighted orders; they include the matrix and group-momentum terms in the physical symbolic calculus. The source-specific graph estimate cannot stop at (5): differentiating $\varepsilon R_5$ with the fast term produces $\partial_\theta R_5$, with no small prefactor.

The extra unitary $U_5=\exp(\varepsilon^2B_5)$ uses the periodic primitive of $R_5-\overline R_5$. Its exact conjugation leaves $\varepsilon\overline R_5$ at first order and moves the oscillatory error to order $\varepsilon^2$. Finite weighted Hadamard factorization controls the remaining terms; an infinite normal form is not used. For $a_L=\chi_Lu_{x,N}$ let

$$
e_{{\rm tr},h}=T_hI_h^{(5)}a_L-I_h^{(5)}Ka_L.
\tag{6}
$$

The complete entry-graph calculation gives $\|e_{{\rm tr},h}\|\le C\varepsilon L^{9/2}$. Its generic centered estimate would use $K\overline R_5a_L$ as an operator of weight nine, yielding $\varepsilon L^{17/2}$. That upper bound is unsuitable at (1). The actual normal packet has a stronger identity:

$$
Ka_L=xa_L+\chi_Lf_{x,N}+j_L,
\qquad j_L=[K,\chi_L]u_{x,N}.
\tag{7}
$$

Consequently

$$
K\overline R_5a_L
=\overline R_5(xa_L+\chi_Lf_{x,N}+j_L)
+[K,\overline R_5]a_L.
\tag{8}
$$

The scalar principal weighted commutator has order at most $4+5-3=6$. The subprincipal matrix and group terms obey the same upper order after their actual factors of $h$ are retained. In particular, an unrestricted matrix commutator is not assigned a fictitious scalar Poisson factor. The cutoff current satisfies $\mathsf S_5(j_L)=O(L^{11/2})$, and (2) controls the source term in (8). Thus the terms in (8) cost $O(L^{11/2})$ instead of $O(L^{17/2})$.

The fast derivative of the next oscillatory term has the same size $\varepsilon\mathsf S_6(a_L)$. Products of two weight-five errors are bounded by $\varepsilon^2\mathsf S_{10}(a_L)$. The physical graph FIO is retained to its smooth $h^2$ symbol and a sufficiently small higher remainder, so its centered derivative has no hidden factor $E^2h^2$. These are the complete symbolic and domain estimates in the entry-graph companion. They give

$$
\boxed{
\begin{aligned}
\|e_{{\rm tr},h}\|&\le C\varepsilon L^{9/2},\\
\|T_he_{{\rm tr},h}\|
&\le C\bigl(\varepsilon L^{11/2}
+\varepsilon^2L^{19/2}+\varepsilon\bigr).
\end{aligned}}
\tag{9}
$$

At (1), the first line is $O(h^{7/48})$, and the second is $O(h^{5/48})$. The higher product is smaller because $\varepsilon L^4=h^{1/6}\to0$. This estimate uses the actual forced packet and complete cutoff current, not an arbitrary-profile weighted norm bound.

## Complete current graph

Write the entry mismatch as

$$
e_{{\rm in},h}=I_h^{(5)}j_L-J_{{\rm in},h}.
\tag{10}
$$

On a fixed-ratio entry collar, remove the common outgoing phase, half-density, and full quadratic connection. The actual prepared amplitude difference is bounded, with the finite covariant derivatives used in the current, by

$$
\mathcal A_L\le C\bigl(\varepsilon L^4+L^{-3/2}
+\varepsilon^2L^5\bigr).
\tag{11}
$$

The first term is the exact central phase adjustment. Its leading coefficient is independent of the fast angle; its fast-angle derivative starts one weighted order later. The second term is the remaining third mixed-cubic interaction after the first two have been matched. The terminal $L^{-1}$ correction is common on both sides. The last term includes the additional periodic preparation and the bounded quadratic and finite-fiber micromotion. Their fast derivatives, as well as the phase-stripped radial derivatives, enter the companion's complete conormal estimate.

The actual current costs $L^{1/2}\mathcal A_L$. One further centered application costs $L^{3/2}\mathcal A_L$, rather than multiplication by the full quartic norm. The double commutator and the transported derivative give this bound; the normal collar version is proved in the source-absorption companion. With the fast derivatives treated separately as above, the physical result is

$$
\begin{aligned}
\|e_{{\rm in},h}\|
&\le C\bigl(\varepsilon L^{9/2}+L^{-1}
+\varepsilon^2L^{11/2}\bigr)=o(1),\\
\|T_he_{{\rm in},h}\|
&\le C\bigl(1+\varepsilon L^{11/2}
+\varepsilon^2L^{13/2}\bigr)=O(1).
\end{aligned}
\tag{12}
$$

The $O(1)$ graph allowance in (12) is sufficient. No error in (9) or (12) is required to be $o(\varepsilon)$, because these terms belong to the explicitly changed core source.

Combining (4), (6), (7), and (10) gives the exact cancellation

$$
G_h=G_{0,h}+e_{{\rm tr},h}+e_{{\rm in},h}.
\tag{13}
$$

The normal source in (2), its exact cutoff commutator, and the physical transfer imply $\|T_hG_{0,h}\|\le C$. Equations (9), (12), and (13) therefore prove

$$
\boxed{
0<c\le\|G_h\|\le C,\qquad
\|T_hG_h\|\le C,\qquad
\|G_h-G_{0,h}\|=o(1).
}
\tag{14}
$$

The lower bound follows from the preserved positive normal flux. Every term remains in the shrinking core in phase space. Applying one common actual finite selection to the source, currents, and tube preserves (13) by exact commutation with $T_h$. Compact-phase bounds and the selected flux floor make (14) uniform over the finite physical frame choices. The finite denominator-cleared charge and Haar operations do not require a separate leading angular approximation.

## A terminal term that cannot be discarded

The need to match the first terminal correction has an explicit actual example, rather than only a large upper bound. In the phase-conjugated normal operator, use $\rho$ for normal radius and write

$$
(K-x)\mathcal T[e^{i\varphi}\rho^{-1}v]
=\mathcal T\left[e^{i\varphi}\rho^{-1}
\left(-\frac\rho{\sqrt{21}}\mathcal Dv+\mathcal C_xv\right)\right].
\tag{15}
$$

The accepted full forced transport satisfies $\mathcal Dv_0=0$ and is unitary. Here $\mathcal C_x=\mathcal C_0-x$. The first terminal integral consequently has the exact offset-dependent part

$$
v_{1,x}-v_{1,0}
=-i\sqrt{21}\,x\rho^{-1}v_0.
\tag{16}
$$

This follows directly by transporting $v_0(s)$ back to $v_0(\log\rho)$ in the terminal integral; $\int_{\log\rho}^\infty e^{-s}\,ds=\rho^{-1}$.

Suppose just this piece is omitted from the tube entry. Let $\chi_L(\rho)=\zeta(\rho/L)$ and let $j_{x,L}$ be its missing normal current. With $s=\rho/L$, its leading stripped amplitude is

$$
j_{x,L}:\quad -x\,s\zeta'(s)v_0.
\tag{17}
$$

The remainder in (15) contributes lower-order terms on the collar. Since the complete $\mathcal D$ annihilates $v_0$, one more centered application has leading stripped amplitude

$$
(K-x)j_{x,L}:\quad
\frac{ixLs}{\sqrt{21}}
\bigl(s\zeta'(s)+s^2\zeta''(s)\bigr)v_0.
\tag{18}
$$

The radial density is $\rho^{-2}d\rho$. If $c_v=\|v_0\|>0$ is its constant transverse and fiber norm, (17) and (18) give

$$
\begin{aligned}
\|j_{x,L}\|
&=|x|c_v L^{-1/2}
\left(\int |\zeta'(s)|^2\,ds\right)^{1/2}
+O(L^{-3/2}),\\
\|(K-x)j_{x,L}\|
&=\frac{|x|c_v}{\sqrt{21}}L^{1/2}
\left(\int |s\zeta'(s)+s^2\zeta''(s)|^2\,ds\right)^{1/2}
+O(L^{-1/2}).
\end{aligned}
\tag{19}
$$

The second integral is strictly positive for a nonconstant cutoff: its integrand is $|s(s\zeta')'|^2$, and $s\zeta'$ vanishes at the collar endpoints but is not identically zero. Thus for $x\ne0$ the missing current tends to zero in norm while its centered graph grows like $\sqrt L$.

This lower bound retains the full unitary forced and Clifford transport. After the exact compact physical preparation, the current-transfer error is $O(\varepsilon L^{9/2})=o(\sqrt L)$ because $\varepsilon L^4\to0$. Hence the same obstruction occurs for its physical centered graph. Other offset-independent terms could cancel it at a particular offset; they cannot justify omitting this explicitly varying term uniformly over a real offset interval. Keeping (16) on both sides of the entry removes the displayed obstruction.

## Remaining tube budget

Let the independently constructed physical tube satisfy

$$
(T_h-x)V_h=-J_{{\rm in},h}+J_{\delta,h}+e_{{\rm bulk},h},
\qquad \|V_h\|=O(L^{-1/2}),\qquad
\|J_{\delta,h}\|\le C\varepsilon^{-1/2}.
\tag{20}
$$

Then $U_h=p_h+V_h$ has the exact identity

$$
(T_h-x)U_h=J_{\delta,h}+G_h+e_{{\rm bulk},h}.
\tag{21}
$$

All entry and inner defects have disappeared from its residual without adding forcing near the fixed outer detector. The sign argument of the source-absorption companion gives $\operatorname{Im}\langle J_{\delta,h},U_h\rangle\le-b<0$ as soon as $e_{{\rm bulk},h}=o(1)$. The actual source has $D_{\delta,h}G_h=O(h^M)$ for every fixed $M$, by its phase-space separation and the same finite-selection graph control.

If the remaining independent construction proves $\|e_{{\rm bulk},h}\|=o(\varepsilon)$ for this well-prepared entry, then at $\eta=\varepsilon^2$ the exact signed resolvent inequality gives

$$
\|D_{\delta,h}(T_h-x-i\varepsilon^2)^{-1}
G_h/\|G_h\|\|\ge c\sqrt\varepsilon.
\tag{22}
$$

The complete-frame background would then have the lower bound $c\varepsilon^{5/2}=ch^{5/6}$. Equations (14) and (19) resolve the centered core-source and entry-current issues; they do not supply the bulk hypothesis of (22). In particular, a formal repeated Volterra correction with uncontrolled fast-angle entry sidebands is not an acceptable substitute for that estimate. No real-boundary width or exact excited eigenstate follows from the present result.
