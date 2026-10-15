# Stationary normalized height comparison

Date: 2026-10-16. Batch: 050. Status: a complete physical Cauchy estimate for two correlated global source responses at positive spectral height, after the original incoming-coefficient normalization. At height comparable to $h$, the same actual order-six residual gives an $O(h^{9/2})$ normalized pair error on the established compact sections. The estimate includes interior forcing and every global return. It does not identify the regularized field with the real-energy global incoming field. The unit [entry](../ENTRY.md) was reread in full. No unchanged certificate was rerun; the deduction awaits independent review.

## Same physical source

Fix one real energy $E$ in the compact corridor energy interval. Keep the actual fifth-order column $P_5(E)$, its original source Hilbert space, and its physical cutoff from [the connected source construction](stationary-connected-source-realization.md). All source and coefficient spaces below are those already used there. Let $H=\mathbb H_h$, and put

$$
f=\chi P_5,
\qquad r=\chi(H-E)P_5,
\qquad j_\chi=[H,\chi]P_5.
\tag{1}
$$

The cutoff equals one near the comparison sections and is supported inside the domain of the jet. Hence $f$ is a globally admissible compact physical column and

$$
(H-E)f=r+j_\chi,
\qquad \|r\|\le C h^6.
\tag{2}
$$

The full collar source $j_\chi$ is retained. Its norm need not have the grade of $r$. Neither source is assumed to lie outside a stationary matching interface; such an interface may depend on $h$.

For $0<\gamma\le1$, set

$$
z_\gamma=E+i\gamma,
\qquad R_\gamma=(H-z_\gamma)^{-1},
\qquad U_\gamma=f-R_\gamma r.
\tag{3}
$$

These are the responses to a correlated pair of complete sources:

$$
\boxed{
\begin{aligned}
f&=R_\gamma\bigl(r+j_\chi-i\gamma f\bigr),\\
U_\gamma&=R_\gamma\bigl(j_\chi-i\gamma f\bigr),\\
U_\gamma-f&=-R_\gamma r.
\end{aligned}}
\tag{4}
$$

Thus their difference is driven by precisely the same small residual as in (2), rather than by two independently bounded large collar responses. Omitting $-i\gamma f$ would change the second field by $i\gamma R_\gamma f$, whose norm need not be small. The real-energy jet and its original coefficient convention have not been replaced by a complex-energy jet.

## Global inverse and local pair

Self-adjointness on the complete physical Hilbert space gives

$$
\|R_\gamma r\|\le\gamma^{-1}\|r\|,
\qquad
\gamma\|R_\gamma r\|^2
=\operatorname{Im}\langle r,R_\gamma r\rangle
\tag{5}
$$

with the inner product linear in its second entry. For source columns, the second identity holds as a positive matrix identity. It includes all interior and exterior parts of the actual inverse; no scattering completeness or matching condition number is used.

We need both physical trace rows. On fixed nested physical neighborhoods around an accepted contact or handoff section, the scaled Cartesian operator is

$$
H=-\frac{h^2}{2}\Delta_x+h^{-2}V_4(x)+V_F(x),
\qquad V_4\ge0.
\tag{6}
$$

The local bounds on $V_F$ and $\Delta V_4$ are independent of $h$. If $(H-z)w=g$ with bounded $\operatorname{Re}z$ and $|\operatorname{Im}z|\le1$, the physical IMS identity first gives

$$
\|w\|_{H_h^1(U_2)}
\le C\bigl(\|w\|+\|g\|\bigr).
\tag{7}
$$

Indeed the local kinetic and nonnegative quartic terms are bounded by $C\|w\|^2+\|w\|\|g\|$, including the fixed cutoff commutator. The [accepted Cartesian graph identity](local-stationary-schur-correction.md#cartesian-graph), applied with a further cutoff, then gives

$$
\|w\|_{H_h^2(U_1)}
\le C\bigl(\|w\|+\|g\|\bigr),
\qquad U_1\Subset U_2.
\tag{8}
$$

In particular the singular multiplier $h^{-2}V_4$ is handled by its positivity, rather than declared uniformly bounded. The scaled trace inequality for the complete value and physical conormal pair yields

$$
\|\mathcal C_\Sigma w\|
\le C h^{-1/2}\bigl(\|w\|+\|g\|\bigr).
\tag{9}
$$

This is the same complete physical trace convention as the local correction theorem, including every fast component on its interior section. It holds uniformly for the moving contact sections with $h/\rho\to0$ and for the fixed handoff sections. It is not a uniform estimate on an enlarged $h$-dependent outer matching interface.

Applying (9) to $w=R_\gamma r$, $g=r$, proves

$$
\boxed{
\|\mathcal C_\Sigma R_\gamma r\|
\le \frac{C h^{-1/2}}{\gamma}\|r\|
\le \frac{C h^{11/2}}{\gamma}.
}
\tag{10}
$$

The same estimate holds simultaneously at the original incoming cap and the observation section. No normal-sign or nonglancing claim about the actual global correction is needed.

## Original incoming normalization

Retain the original extractor, including its complete physical source decorations:

$$
G=\Gamma_{2,h}\mathcal C_-,
\qquad B=Gf,
\qquad A_\gamma=GU_\gamma=B-GR_\gamma r.
\tag{11}
$$

The existing same-jet comparison gives $B=I+O(h^3)$, and the full incoming extractor is bounded on the accepted pair space. Put

$$
\widehat f=fB^{-1},
\qquad
\widehat U_\gamma=U_\gamma A_\gamma^{-1},
\qquad Q_f=I-\widehat fG.
\tag{12}
$$

Let

$$
\kappa_\gamma=\|GR_\gamma r B^{-1}\|.
\tag{13}
$$

When $\kappa_\gamma<1$, the normalization is an actual inverse, with

$$
\|A_\gamma^{-1}\|
\le \frac{\|B^{-1}\|}{1-\kappa_\gamma}.
\tag{14}
$$

Direct subtraction, before estimating either column, gives

$$
\boxed{
\widehat U_\gamma-\widehat f
=-Q_fR_\gamma r A_\gamma^{-1}.
}
\tag{15}
$$

Both normalized columns have exactly the original incoming coefficient, $G\widehat U_\gamma=G\widehat f=I$. The full reference pairs are uniformly bounded on the fixed finite-order source graphs. Equations (10), (13)--(15) therefore prove

$$
\boxed{
\begin{aligned}
\kappa_\gamma&\le C h^{11/2}/\gamma,\\
\|\mathcal C_\Sigma(\widehat U_\gamma-\widehat f)\|
&\le\frac{C h^{11/2}}{\gamma(1-\kappa_\gamma)}.
\end{aligned}}
\tag{16}
$$

In particular, for fixed $0<c<C<\infty$ and $ch\le\gamma\le Ch$, normalization is invertible for small $h$ and

$$
\boxed{
\|\mathcal C_\Sigma(\widehat U_\gamma-\widehat f)\|
\le C h^{9/2}=o(h^{13/3}).
}
\tag{17}
$$

This estimate concerns the complete normalized difference. In the fixed matching representation of [the source-return calculation](binary-source-return-dwell.md#original-incoming-normalization), normalization replaces $M$ by $M-\eta T$. That source-dependent matrix need not be accretive. Equation (17) does not estimate its unrestricted inverse, nor separate its response from the particular solution. It bounds their physical sum while preserving the correlation in (4).

## Two correlated height responses

Keep $E,f,r,G$ fixed while the height varies. For $\gamma_1,\gamma_2>0$, define $Q_{\gamma_1}=I-\widehat U_{\gamma_1}G$. The normalized difference identity and the resolvent identity give

$$
\boxed{
\widehat U_{\gamma_2}-\widehat U_{\gamma_1}
=-i(\gamma_2-\gamma_1)
Q_{\gamma_1}R_{\gamma_2}R_{\gamma_1}r
A_{\gamma_2}^{-1}.
}
\tag{18}
$$

All coefficient-normalization terms are already included. To estimate its complete trace, apply (9) to $w=R_{\gamma_2}R_{\gamma_1}r$ and $g=R_{\gamma_1}r$. For $0<\gamma_j\le1$ this yields

$$
\|\mathcal C_\Sigma R_{\gamma_2}R_{\gamma_1}r\|
\le \frac{C h^{-1/2}}{\gamma_1\gamma_2}\|r\|.
\tag{19}
$$

On a height range where the inverses and normalized reference pairs in (14)--(16) remain bounded,

$$
\boxed{
\|\mathcal C_\Sigma(\widehat U_{\gamma_2}-\widehat U_{\gamma_1})\|
\le C h^{11/2}
\frac{|\gamma_2-\gamma_1|}{\gamma_1\gamma_2}.
}
\tag{20}
$$

In particular the complete normalized height derivative is bounded by $C h^{11/2}/\gamma^2$. At $\gamma\asymp h$ this is $O(h^{7/2})$. This derivative freezes the real-energy source family; it is not the physical energy derivative. Differentiating $E\mapsto f(E),r(E),G(E)$ retains their additional derivatives, which have not been supplied by this argument.

## Comparison with the selected local field

There is also a comparison with the accepted exact local realization using the same residual. Let $L_E$ be the connected local inverse and put

$$
Z=f-L_Er,
\qquad A_L=GZ,
\qquad \widehat Z=ZA_L^{-1}.
\tag{21}
$$

These fields are compared only on the common buffered neighborhood where the local inverse is defined and $\chi=1$. The existing estimate is

$$
\|\mathcal C_\Sigma L_Er\|
\le C h^{-3/2}\|r\|.
\tag{22}
$$

Both incoming normalizers are genuine for the height range of (17). With $Q_L=I-\widehat ZG$, the exact difference is

$$
\boxed{
\widehat U_\gamma-\widehat Z
=Q_L(L_E-R_\gamma)r A_\gamma^{-1}.
}
\tag{23}
$$

Thus

$$
\|\mathcal C_\Sigma(\widehat U_\gamma-\widehat Z)\|
\le C\left(h^{-3/2}+\frac{h^{-1/2}}\gamma\right)\|r\|
=O(h^{9/2})\quad(\gamma\asymp h).
\tag{24}
$$

The original order-three phase-supported change from the order-two incoming pair is common to this comparison. No new occupation is independently normalized or launched. Equation (24) compares the same selected local realization with the regularized global response, retaining both physical rows; it does not turn the latter into a homogeneous real-energy scattering column.

## Remaining real-energy term

The global equations of the regularized field are exact:

$$
\boxed{
\begin{aligned}
(H-z_\gamma)\widehat U_\gamma
&=(j_\chi-i\gamma f)A_\gamma^{-1},\\
(H-E)\widehat U_\gamma
&=(j_\chi-i\gamma R_\gamma r)A_\gamma^{-1}.
\end{aligned}}
\tag{25}
$$

Inside the collar its real-energy residual is $-i\gamma R_\gamma r A_\gamma^{-1}$, with norm at most $C\|r\|=O(h^6)$. The finite-height inverse has controlled the correction without improving that residual to zero.

If a specified real boundary inverse $R_0$ and compatible full normalization are available for this source, let $U_0=f-R_0r$. Before taking a limit, the missing difference is

$$
\widehat U_0-\widehat U_\gamma
=-(I-\widehat U_\gamma G)(R_0-R_\gamma)r A_0^{-1}.
\tag{26}
$$

The established spectral accretivity estimate does not bound this expression as $\gamma\downarrow0$, nor ensure the real normalization is invertible. A matching-kernel condition, continuous return response, and the actual normalization derivative remain in that step. The finite-height bounds therefore establish (17), (20), and (24) for the actual correlated source pair, while leaving the real-energy global incoming comparison and the absolute integrated wave-operator energy graph open.
