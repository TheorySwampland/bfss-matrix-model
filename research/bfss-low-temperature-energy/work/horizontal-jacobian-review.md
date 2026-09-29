# Horizontal Jacobian review

This is the final independent audit of [horizontal Jacobian bound](horizontal-jacobian-bound.md). The complete consolidated source, [normal-tube kinetic comparison](normal-tube-metric-review.md) through equation (24), the [entry](../ENTRY.md), and the [problem](../input/problem.md) were read.

**Result: pass.** All equations (1)–(16), including the sharper constants, the moving normal vector, the connection-horizontal derivative, and the stated form-domain and scope restrictions, are correct. No substantive correction is requested. An independently derived bound \(3N^3/\rho^2\) on the same cone supplies a separate, weaker cross-check; the consolidated source proves the stronger bounds recorded below.

## Shape contraction

The orthogonal tangent splitting into the Cartan space and normalized orbit space gives exactly the source's block matrix

\[
S_Y=
\begin{pmatrix}
0&-P_{\mathcal C}W\\
-W^*P_{\mathcal C}&-U^*W
\end{pmatrix}.
\]

The signs follow from skew-adjointness of the infinitesimal conjugation action. The normal constraint makes the orbit block symmetric. The Cartan and orbit projections are orthogonal, so the two blocks can be bounded together:

\[
2\|P_{\mathcal C}C_Z\Omega^{-1}\|_{\rm HS}^2
+\|U^*C_Z\Omega^{-1}\|_{\rm HS}^2
\le2\|C_Z\Omega^{-1}\|_{\rm HS}^2.
\]

The adjoint Casimir then gives \(\|S_Z\|_{\rm HS}^2\le4N\|Z\|^2/\rho^2\). This is the required operator bound for the linear map \(Z\mapsto S_Z\), with no extra normal-dimension factor. Minimality permits replacing \(A^{-1}\) by \(A^{-1}-1\) in the log-determinant derivative, proving equation (6). The estimates \(\|Y\|^2\le pNa^2\) and \(\|W\|_{\rm op}\le2\sqrt p\,a/\rho\) have the stated normalization.

## Moving frame and horizontal derivative

Simultaneous conjugation preserves the Jacobian, but its transported normal vector has normal velocity \(P_\perp[K,Y]\). Thus the horizontal derivative is

\[
H_{[K,D]}\ell=-\langle\nabla_Y\ell,P_\perp[K,Y]\rangle,
\]

rather than zero. Color Parseval followed by the commutator estimate gives equation (9) without a color multiplicity loss.

Along a diagonal direction \(H\), the derivative of each normalized root-orbit tangent lies in that root's spatial perpendicular space. The fixed Cartan frame and the normalized orbit frame are therefore intrinsically parallel. Normal parallel transport simultaneously imposes

\[
Y'=-S_YH=UW^*H.
\]

Keeping this derivative is essential. The formula for \(W'\) includes \(C_{Y'}\Omega^{-1}\), and the Casimir estimate applies to this tangent \(Y'\) as well as to normal vectors.

The frequency and frame derivative estimates in (11) use only \(\omega_{ab}\ge\rho\) and the exact identity \(\sum_{a<b}|H_b-H_a|^2=N\|H\|^2\). The two real coordinates of each root account for the factor two. Equal frequencies on different roots cause no singularity because the root basis stays fixed; no spectral eigenframe across different roots is differentiated.

The derivative of the shape block splits into its \(W'\) part and the remaining block \(-U'^*W\). Orthogonality bounds the former by \(\sqrt2\|W'\|_{\rm HS}\), while the latter is bounded by \(b\|U'\|_{\rm HS}\). Together with \(\|W'\|_{\rm HS}\le2bu\), this proves the sharper coefficient \(2\sqrt2+1\) in (13).

Because the tangent frame is intrinsically parallel and \(Y\) is normally parallel, this ordinary block derivative is the full covariant derivative needed for the horizontal log determinant. Differentiating minimality gives \(\operatorname{Tr}S_Y'=0\). Equation (14) is consequently valid for every simultaneous diagonal direction \(H\). Taking the supremum over unit \(H\) yields the norm of the entire derivative functional; one must not multiply by another tangent dimension.

## Constant and kinetic comparison

Squaring (14) and adding the orthogonal orbit contribution gives exactly

\[
\frac{16p^2(22+8\sqrt2)}{(1-\kappa)^2}
\frac{N^3a^4}{\rho^6}.
\]

At \(p=9\), \(a/\rho\le1/32\), and \(\kappa=5/16\), the unweighted coefficient is

\[
\frac{81(22+8\sqrt2)}{256\cdot121}<\frac1{10}.
\]

Multiplication by the inverse-metric bound \((1-\kappa)^{-2}\) gives \(81(22+8\sqrt2)/121^2<1/5\). Thus both estimates in (2), including the weighted one used in the kinetic comparison, pass.

Apply \(|v-w|^2\ge|v|^2/2-|w|^2\) inside the exact weighted horizontal square. The drift is one half of the horizontal gradient, so its scalar cost is

\[
\frac1{8N}\frac{N^3}{5\rho^2}
=\frac{N^2}{40\rho^2}.
\]

The retained kinetic coefficient is \(1/[4N(1+\kappa)^2]=64/(441N)\). Since \(N^2\le4d/3\), the extra cost is at most \(d/(30\rho^2)\). Combining it with the source's \(986d/\rho^2\) cost justifies the convenient rounded coefficient \(987d/\rho^2\). No connection term is removed except the real Jacobian drift that has now been explicitly bounded.

## Domain and scope

The comparison is first an identity and inequality on the compact core of an injective normal patch contained in the stated cone. On a region with \(\rho\ge\rho_0>0\), the negative scalar majorant is uniformly bounded. The pullback and Jacobian isometry, followed by Friedrichs form closure, give the claimed closed-form comparison. The retained connection acts on both the normal fiber and any unitary fermion trivialization.

The source correctly does not infer global injectivity, collision coverage, a uniform localization scheme, or a factorization or bound for the actual singlet heat trace. Equation (16) is an established local physical kinetic comparison, with those global tasks still outstanding.

