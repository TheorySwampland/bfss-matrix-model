# Radial family coercivity

Date: 2026-10-14. Batch: 039. Status: an actual finite-family absolutely continuous observation theorem in the original contact source gauge. The derivation awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note extends the [complete contact observation](complete-contact-higher-pair-observation.md) by varying its radial profile. It uses the same comparison precision and does not recalculate its unchanged internal coefficients.

## Result

Keep the ordinary type $\Lambda=(6,6,6,0)$, physical conjugation sign $-1$, full Clifford content, and physical angular inclusion of [the fixed-type packet](fixed-type-crossing-packet.md). Fix its sufficiently large bend speed $v$, all regular sections and energy windows, and an integer $N\ge1$, independently of $h$. Let

$$
\mathcal H_N=\operatorname{span}\{\phi_0,\ldots,\phi_N\}
\subset L^2(\mathbb R,dx),\qquad
\phi_n(x)=\frac{H_n(x)e^{-x^2/2}}{(2^n n!\sqrt\pi)^{1/2}},
\qquad
\mathcal E_N=\mathcal H_N\otimes V_\Lambda.
\tag{1}
$$

Define the uncompressed derivative

$$
D_N=-\partial_x:\mathcal H_N\longrightarrow\mathcal H_{N+1},
\qquad G_N=D_N^*D_N.
\tag{2}
$$

There are exact isometries

$$
S_h:\mathcal E_N\longrightarrow\mathcal H_{\Lambda,-},\qquad
Z_h:\mathcal E_{N+1}\longrightarrow
\mathcal H_{\mathrm{ac}}(\mathbb H_h)\cap\mathcal H_{\Lambda,-}
\tag{3}
$$

with the following properties. The range of $S_h$ is exactly the family obtained by replacing the original normal radial Gaussian by $f\in\mathcal H_N$ and applying the original physical preparation, including $\mathcal J_2U_{\mathrm{nf}}T_\rho$ and its energy filters. The detector family has the same later propagation and actual binary comparison as the complete contact theorem. With $\mathcal U_h=e^{-it_{f,h}\mathbb H_h/h}$,

$$
\boxed{
Z_h^*\mathcal U_hS_h
=K\mu_\Theta C_v h^{25/6}(D_N\otimes I_{V_\Lambda})
+O_{\mathrm{op},N}(h^{67/16}),
\qquad
K=\sqrt\chi\,c_1\kappa^{-2/3}b_Y>0.
}
\tag{4}
$$

The constants $\chi,c_1,\kappa,b_Y,C_v\ne0$ are exactly those of the complete contact observation; in particular $K=\sqrt2A_D$. The selector constant $\mu_\Theta>0$ is defined in (12). The error in (4) is an operator norm on the whole finite source space, not a separate normalized estimate for each basis vector.

The derivative Gram is strictly positive:

$$
\boxed{G_N\ge\frac{1}{4(2N+1)}I_{\mathcal H_N}.}
\tag{5}
$$

Consequently there are $c_N>0$ and $h_N>0$ such that

$$
\boxed{
\|P_{\mathrm{ac}}(\mathbb H_h)S_hF\|
\ge c_Nh^{25/6}\|F\|,
\qquad F\in\mathcal E_N,\quad0<h<h_N.
}
\tag{6}
$$

The source space has dimension $(N+1)d_\Lambda$, where $d_\Lambda=4\,744\,224$. Its $N+1$ independent radial multiplicity modes can be superposed arbitrarily. Constants need not be uniform as $N$ grows. Neither this space nor its orthogonal complement is asserted invariant under $\mathbb H_h$.

## Source family

Write $x=(|p|-\nu)/\sqrt h$, and keep the angular map $T(\widehat p)$, annular cutoff $\zeta$, tangential envelope, spatial cutoff, and Weyl saturation from the fixed-type construction. For $f\in\mathcal H_N$ replace its momentum-shell coefficient by the linear map

$$
\widehat F_{h,f}(p)=
\Omega_7^{-1/2}|p|^{-7/2}h^{-1/4}
\zeta(|p|)f\left(\frac{|p|-\nu}{\sqrt h}\right)T(\widehat p).
\tag{7}
$$

No individual normalization depending nonlinearly on $f$ is made. On a fixed finite Hermite space all Schwartz seminorms used in the contact and continuation proofs are bounded by $C_N\|f\|$. Therefore the cutoff changes its profile Gram by $O_N(h^M)$ for every fixed $M$, and the angular physical lift has the same fixed Schur normalization as before.

Let $B_h:\mathcal E_N\to\mathcal H_{\Lambda,-}$ denote this linear lift followed by the unchanged exact source recipe

$$
\mathcal J_2U_{\mathrm{nf}}T_\rho D_h(-\rho,0).
\tag{8}
$$

All fixed preparation filters are retained. The known reconstruction Gram estimate gives $B_h^*B_h=I+O_N(h^3)$; the weaker exponent displayed here is sufficient. Set

$$
S_h=B_h(B_h^*B_h)^{-1/2}.
\tag{9}
$$

This is an exact isometry with exactly the same range as $B_h$. It introduces no component in a separately adjustable bright occupation. It only changes coordinates in the specified radial family. In particular, $S_h(\phi_0\otimes v)$ need not equal the individually normalized original Gaussian column literally: that original column is $S_hF$ for $F=(B_h^*B_h)^{1/2}(\phi_0\otimes v)/\|B_h(\phi_0\otimes v)\|$, whose coordinate differs from $\phi_0\otimes v$ by $O_N(h^3)$.

The radial multiplier preserves the exact ordinary type, physical sign, and disconnected Weyl condition. The odd tangential $C$ factor is unchanged. The full compensated angular operator, both incoming harmonic degrees, all later retained occupation decorations, and the actual source endpoint gauge remain those of the original construction.

## Contact derivative

The dark identity $L_{D,p}F_{h,f}=0$ holds for every radial profile: it is the pointwise angular identity $L_{D,\widehat p}T(\widehat p)=0$. In $L_{D,q}F_{h,f}$ its radial derivative cancels for the same reason, leaving the original $O_N(h)$ angular defect. Thus the homogeneous scalar annihilator system and the outgoing inverse-gap tail proof apply uniformly on $\mathcal H_N$.

After the internal Yukawa insertion, radial differentiation does survive. The exact formula is (19) of the fixed-type packet. Its leading term uses

$$
ih\partial_r\bigl[h^{-1/4}f((r-\nu)/\sqrt h)\bigr]
=i\sqrt h\,h^{-1/4}f'(x).
\tag{10}
$$

Multiplying by the $i\sqrt\chi c_1\kappa^{-2/3}h^{2/3}$ contact coefficient gives the signed derivative $-\partial_x$. Derivatives of $r^{-7/2}$, the annular cutoff, and the angular coefficient are lower order. Consequently the complete matched outgoing contact coefficient is

$$
P_D\mathscr S_{\Lambda,h}^{d}F_{h,f}
=Kh^{7/6}\,\mathcal I_{D,h}(D_Nf)
+O_{\mathrm{op},N}(h^{19/16}),
\tag{11}
$$

where $\mathcal I_{D,h}$ includes the same fixed tangential envelope and normalized internal coefficient $\widehat\beta=\beta/b_Y$. This formula concerns the radiative coefficient after the original endpoint identification. The bare order-$h$ $D$ tail of the intact triangle is still canceled by the actual outgoing nonresonant boundary term.

For $f=\phi_0$, $D_N\phi_0=\phi_1/\sqrt2$, so (11) recovers $A_D=K/\sqrt2$ without changing the original phase convention. Every comparison used in (11) is linear before taking a norm. Its finite set of weighted bounds is uniform on the unit sphere of $\mathcal H_N$.

## Linear detector

Let $s=p_C/h^{1/3}$ and let $\tau(s)=\phi_1(s)$ be the fixed tangential momentum profile, up to its irrelevant constant Fourier phase. Choose the same nonnegative even selector $\Theta(s)=\theta(s)+\theta(-s)$ away from $s=0$. Put

$$
n_\Theta=\|\Theta\tau\|_{L^2}>0,
\qquad
\mu_\Theta=\frac{\langle\Theta\tau,\tau\rangle}{n_\Theta}>0.
\tag{12}
$$

For a detector radial profile $g\in\mathcal H_{N+1}$ use $g\otimes\Theta\tau/n_\Theta$, with the complete selected internal coefficient and its physical angular lift. This normalization is fixed independently of $g$ and $f$. In particular it does not divide by $\|D_Nf\|$.

Transport this family with the exact two-switch canonical map and its half-density from the squeezed-passage theorem, then to the final strict binary section with the same endpoint factors. The scalar action is not replaced by its quadratic Taylor polynomial. Any finite-family Gram normalization needed for the microlocally unitary Fourier integral map is made before binary matching. Its usual $O_N(h^{1/3})$ calibration changes (4) by less than the stated error: it acts by a matrix within the already estimated detector family and therefore multiplies the complete small observation map. A norm bound against the unit-sized source background is not substituted for that matrix calculation.

Call the resulting isometric finite-family regular synthesis $R_h$. All interface left parametrices, retained source subtractions, and Cook integrals in the [fifth-order binary comparison](binary-fifth-order-comparison.md) are linear. Applying them to $R_h$ gives a linear map $\widetilde Z_h$ with image in the actual absolutely continuous subspace and

$$
\|\widetilde Z_h-R_h\|_{\mathrm{op},N}\le C_Nh^5.
\tag{13}
$$

Finally define $Z_h=\widetilde Z_h(\widetilde Z_h^*\widetilde Z_h)^{-1/2}$. Its Gram is exactly $I$ and (13) remains true with $Z_h$. All Gram matrices commute with the ordinary representation, so these operations preserve the full physical multiplet rather than selecting a single column or replacing Cartan operators by scalar expectations.

The squeezed passage applied to (11) gives $C_vh^3$ times its radial profile, the exact broken-ray propagation having been absorbed into $R_h$. Pairing the unselected original tangential envelope with (12) gives $\mu_\Theta$. Its contact remainder is controlled by the same adjoint $D$ observation norm $O(h^3)$. The complete history bounds from batch 038 are uniform on the present finite Schwartz family: the contact remainder is $O_N(h^{67/16})$, the new tail costs $O_N(h^{17/4})$, the squeezed passage remainder costs $O_N(h^{13/3})$, exceptional contact histories cost $O_N(h^{69/16})$, source reconstruction mismatch and further cross-total routes cost $O_N(h^{9/2})$, and actual comparison costs $O_N(h^5)$. The intact-triangle and unbroken detector histories retain their fixed phase separation.

This proves (4) first for $B_h$. Multiplication on the right by the finite Gram factor in (9) proves it for $S_h$; the change acts inside an already estimated small observation map. A bare $O(h^3)$ source norm estimate is not used as the observation error.

## Positive Gram

The derivative acts by

$$
D_N\phi_n=-\sqrt{\frac n2}\phi_{n-1}
+\sqrt{\frac{n+1}{2}}\phi_{n+1},
\tag{14}
$$

with the missing $\phi_{-1}$ term zero. Thus, for indices between $0$ and $N$,

$$
(G_N)_{nn}=n+\frac12,\qquad
(G_N)_{n,n+2}=(G_N)_{n+2,n}
=-\frac12\sqrt{(n+1)(n+2)},
\tag{15}
$$

and all other entries vanish. The output $\phi_{N+1}$ in (14) is retained. Compressing the derivative back to $\mathcal H_N$ changes this observation and can introduce a false kernel.

For $f\in\mathcal H_N$, integration by parts and the harmonic-oscillator bound give

$$
\|f\|^2=-2\operatorname{Re}\langle xf,f'\rangle
\le2\|xf\|\|f'\|,
\qquad
\|xf\|^2\le\langle f,(-\partial_x^2+x^2)f\rangle
\le(2N+1)\|f\|^2.
\tag{16}
$$

This proves (5). Already for $N=1$, the two radial modes have $G_1=\operatorname{diag}(1/2,3/2)$.

For a positive leading observation, set

$$
W_N=D_NG_N^{-1/2},\qquad
T_h=e^{i\arg C_v}Z_h(W_N\otimes I_{V_\Lambda}),\qquad
c=K\mu_\Theta|C_v|>0.
\tag{17}
$$

Then $T_h$ is an exact isometry into the absolutely continuous subspace and

$$
\boxed{
T_h^*\mathcal U_hS_h
=c h^{25/6}(G_N^{1/2}\otimes I_{V_\Lambda})
+O_{\mathrm{op},N}(h^{67/16}).
}
\tag{18}
$$

Its observed radiation Gram is

$$
S_h^*\mathcal U_h^*T_hT_h^*\mathcal U_hS_h
=c^2h^{25/3}(G_N\otimes I_{V_\Lambda})
+O_{\mathrm{op},N}(h^{25/3+1/48}).
\tag{19}
$$

Equations (5) and (18) imply (6), for example with $c_N=c/[4\sqrt{2N+1}]$ after decreasing $h_N$. The square observation matrix in (18) is invertible for small $h$, with inverse norm $O_N(h^{-25/6})$. Thus coherent superpositions of the radial modes cannot cancel the whole detector family within this source space. A single scalar detector would still have a kernel when $N\ge1$.

## Stationary consequence

There is an exact limited consequence for any actual point-spectrum vector $\psi$. For every $F\in\mathcal E_N$,

$$
\|\psi-S_hF\|
\ge\|P_{\mathrm{ac}}(\mathbb H_h)S_hF\|
\ge c_Nh^{25/6}\|F\|.
\tag{20}
$$

In particular $\operatorname{Ran}S_h$ has zero intersection with the point subspace. If a stationary vector is decomposed as $\psi=S_hF+r$, its remainder must supply a cancelling absolutely continuous component and has norm at least the right side of (20). This is a necessary global cancellation size, not a proof that such a remainder is impossible.

The bound is for a fixed finite radial class. On the full radial $L^2$ space, $-\partial_x$ has trivial kernel on its Sobolev domain but has no positive lower bound: $f_L(x)=L^{-1/2}f(x/L)$ has unit norm and $\|f_L'\|=L^{-1}\|f'\|$. Accordingly no uniform limit as $N\to\infty$, or growing $N=N(h)$, follows from this theorem. The family also retains an energy spread of order $\sqrt h$; it is not a sharp-energy radiation matrix.

The exact preparation-correction mechanism in [local dark preparation](exact-dark-preparation.md) permits different incoming physical components outside the family (8). Nothing here prohibits their coherent cancellation. The additional [polarization kernel](contact-polarization-observation-kernel.md) concerns the leading full-Clifford coefficient, while [stationary Cauchy freedom](stationary-contact-cauchy-freedom.md) separates local stationary freedom from global source matching. The unresolved spectral question still requires global compatibility of the complete stationary source.
