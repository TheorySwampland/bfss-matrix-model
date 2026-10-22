# Binary channel with one test derivative

## Result

The actual global binary channel equation admits an $H^1$ test estimate at a precision strictly better than $R^{-3}$. The higher center derivatives in the finite parametrix can be avoided by separating low center frequencies from high ones. High-frequency tests are lifted directly in the intrinsic physical chart with the complete moving joint inverse; they are not Taylor-expanded through a coordinate change.

Use the actual intrinsic target $J_{\mathrm{ref}}\Omega_{c,L(c)}$ of [the global comparison](binary-intrinsic-channel-gluing.md) and [the amplitude note](binary-smoothed-channel-amplitude.md), with the same normalized child dilation, residual Gauss action, full relative Clifford module and physical cutoffs. Fix the rank and

$$
2<s<\frac94,\qquad
\|\langle U\rangle^s\Omega_{N-1}\|<\infty,
\qquad L(c)=\delta_N|c|.
\tag{1}
$$

The required position moment $2s<9/2$ is within the accepted moment range. Let $\Psi_N$ be an actual parent common zero mode, and let $a(C)$ be its coefficient in this same intrinsic target, with $C$ the canonical relative center. Then there is $\varepsilon_R\to0$ such that

$$
\boxed{
\left|\langle a,D_\alpha\varphi_R\rangle\right|
\le\varepsilon_R R^{-1-s}\sqrt{M_R}\,
\|\varphi\|_{H^1},
\qquad
\varphi_R(C)=R^{-9/2}\varphi(C/R),
\quad\alpha=1,\ldots,16.
}
\tag{2}
$$

Here $M_R$ is the parent mass on a fixed enlarged physical shell containing the localized lifts. The shells retain finite dyadic overlap. The estimate is initially proved for smooth annular tests and extends by $H^1$ density. It has one test derivative, rather than the previous $H^8$ norm.

The underlying local lift error is bounded by

$$
o(R^{-1-s})+O_N(R^{-13/4}).
\tag{3}
$$

The second term is absorbed into the first precision because $s<9/4$. The loss from the earlier range $s<5/2$ is explicit. It is the balance between a low-frequency center-coordinate shear and a high-frequency retained normal response.

Equation (2) concerns the actual selected channel, not the full parent wavefunction. It does not prove that its leading asymptotic coefficient is nonzero, make the constants uniform in rank, or decide the positive point-spectrum problem. The stronger multipole consequence can use the weighted Dirac argument in [the weak asymptotic note](binary-weak-channel-asymptotic.md), now with an $H^{-1}$ source and an $L^2$ remainder.

## Compact center-frequency split

Fix a physical center shell and put $\Lambda=R^{-\gamma}$, $0<\gamma<1$. Let $P_{\rm lo}=m(p_C/\Lambda)$, where $m$ is smooth, equals one near zero and vanishes outside a fixed ball. Choose a smooth center cutoff $\zeta_R$ equal to one on the original test support and supported in a fixed larger shell. Define

$$
f_{\rm lo}=\zeta_RP_{\rm lo}\varphi_R,
\qquad
f_{\rm hi}=\varphi_R-f_{\rm lo}
=\zeta_R(1-P_{\rm lo})\varphi_R.
\tag{4}
$$

Both pieces are compactly supported and their sum is exactly the original test. No Fourier tail is discarded. In particular there is no center-tube leakage to an unlocalized source. The cutoffs and their derivatives are included in the following estimates:

$$
\begin{aligned}
\|f_{\rm lo}\|&\le C\|\varphi\|_{H^1},\\
\|p_C^jf_{\rm lo}\|
&\le C_jR^{-1-(j-1)\gamma}\|\varphi\|_{H^1}
\quad(j\ge1),\\
\|f_{\rm hi}\|&\le CR^{\gamma-1}\|\varphi\|_{H^1},\\
\|p_Cf_{\rm hi}\|&\le CR^{-1}\|\varphi\|_{H^1}.
\end{aligned}
\tag{5}
$$

The second estimate follows from the compact Fourier support before multiplying by $\zeta_R$ and the product rule afterwards. The high-frequency $L^2$ estimate is $\|(1-P_{\rm lo})f\|\le C\Lambda^{-1}\|p_Cf\|$. Multiplication by a fixed smooth angular partition preserves all four estimates, since each physical derivative of the partition costs $R^{-1}\le\Lambda$.

The Fourier multipliers are never commuted through a physical charge, a moving fast projection, a child cutoff or a chart map. They split the scalar center input first; each compact piece is then treated by its actual physical operator. This removes the need to estimate a coefficient commutator with a Fourier cutoff.

## Low-frequency lift

Use the actual five-term recurrence of [the expanding-child parametrix](binary-expanding-charge-parametrix.md), followed by its same-chart common-target correction and the physical comparison in [the intrinsic note](binary-intrinsic-channel-gluing.md). Reconsider their finite differential words using (5), instead of inserting a large rescaled $H^8$ norm.

The ordinary-child graph estimate assigns costs $1$ to $U$ and $1/2$ to each momentum or scalar curvature letter $Z\in\{p_U,F\}$. On $L=\delta_NR$,

$$
\|U^dW_k\Omega_L\|
\le C R^{(d+k/2-s)_+},
\qquad
\|U^dW_k\Omega_L\|=o(R^{d+k/2-s})
\quad\text{if }d+k/2>s.
\tag{6}
$$

The all-child words in the normal recurrence remain

$$
R^{-7/2}W_5\Omega_L,
\qquad R^{-4}W_6\Omega_L,
\tag{7}
$$

and are $o(R^{-1-s})$. If one of the five slow derivatives in the first word acts on $f_{\rm lo}$, the remaining child word has length at most four and is uniformly bounded; that term is $O(R^{-9/2})\|\varphi\|_{H^1}$. In the second word, a single center derivative leaves at most five child letters, giving $o(R^{-5}R^{5/2-s})$. More center derivatives improve these estimates by (5). Derivatives hitting the moving coefficient, dilation or child cutoff are the already controlled product-rule terms; the variable cutoff contribution remains $o(R^{-1-s})$.

The retained remainder contains $R^{-4}U^3$, $R^{-4}UZ$, $R^{-4}W_{\le3}$ and smaller words. The first is $o(R^{-1-s})$, and the others are bounded with room to spare. The cubic child commutator is removed by the same actual anisotropic dilation. Its center-connection cost and the closed cubic center-derivative terms are $O(R^{-4})$ under (5).

The additional coordinate comparison requires separate attention. Its leading mean center shift acts on the target as $R^{-2}p_C(Df)$. It is not normal and cannot be eliminated by a fast inverse. For the low piece, however,

$$
R^{-2}\|p_C^2f_{\rm lo}\|
\le CR^{-3-\gamma}\|\varphi\|_{H^1}.
\tag{8}
$$

All other terms in the finite coordinate comparison are smaller. Its spin-mixing normal source has size $R^{-3/2}\|p_Cf_{\rm lo}\|=O(R^{-5/2})$; the two finite fast corrections leave $O(R^{-7/2})$. The centered child-shift source has size $R^{-2}\|p_U\Omega_L\|\|p_Cf_{\rm lo}\|=O(R^{-3})$ and its correction has the same remainder. A second center Taylor derivative comes with at least $R^{-4}$ and has $\|p_C^3f_{\rm lo}\|\le CR^{-1-2\gamma}\|\varphi\|_{H^1}$. Mixed child/center Taylor words are bounded by (6). The exact full-background linear fast identification and its differentiated connection remain those already established in the intrinsic note.

The low-frequency lift therefore has the common intrinsic target and error

$$
\boxed{
\|\mathcal E_{\rm lo}\|
\le\left[o(R^{-1-s})+C_NR^{-3-\gamma}
+C_NR^{-7/2}\right]\|\varphi\|_{H^1}.
}
\tag{9}
$$

This argument only uses a finite number of derivatives, but bounds them by (5); it is not an interpolation of the old $H^8$ estimate.

## Exact intrinsic coefficient class

The high-frequency lift is constructed in the intrinsic chart itself. Taylor expansion of $f_{\rm hi}(C+\delta C)$ is not used: at arbitrarily large center frequencies even a shift $\delta C=O(R^{-2})$ need not be small on $Df_{\rm hi}$ in the $H^1$ input norm.

Here is the first-order coefficient control needed in that chart. Work on a fixed small angular cell, $|U|\le2\delta_NR$, and the native fast tube $|z|\le a_NR$. Put $\bar b=b/R$ and $\xi=z/R$. The exact gauge map is obtained by inverting only the separated cross-color block. Its rescaled implicit Jacobian stays uniformly invertible on the closure of this tube. The analytic implicit-function theorem at fixed matrix dimension therefore bounds every fixed finite number of its derivatives in $(\bar b,\xi)$ uniformly in $R$.

After the exact full-background linear fast identification, its coordinate and fermion blocks have the forms

$$
\begin{aligned}
b'&=b+R\mathcal B_2(\bar b,\xi),
&\partial_\xi^j\mathcal B_2&=O(|\xi|^{(2-j)_+}),\\
z'&=\mathcal L(\bar b)z+R\mathcal Z_3(\bar b,\xi),
&\partial_\xi^j\mathcal Z_3&=O(|\xi|^{(3-j)_+}).
\end{aligned}
\tag{10}
$$

The off-diagonal slow/fast fermion rotation is $O(\xi)$, its diagonal correction is $O(\xi^2)$, and the positive half-density has the corresponding analytic derivative bounds. Slow derivatives of $\mathcal L$ are kept exactly. These are differentiated statements about the actual map, stronger than just its displacement sizes.

Set $x=R^{1/2}z$. The first-order chain rule gives the following complete types of additional coefficient:

| Geometric term | Actual scaled operator type |
| --- | --- |
| $\partial_z\delta b=O(z/R)$ | $R^{-3/2}x\,p_b$ |
| Fermion mixing times $p_z$ | $R^{-1}x p_x$ |
| $\partial_z\delta z=O(z^2/R^2)$ | $R^{-5/2}x^2p_x$ |
| $\partial_b\delta b=O(z^2/R^2)$ | $R^{-3}x^2p_b$ |
| Fermion mixing times child curvature | $R^{-3/2}x F_{\rm child}$ |
| Shift of child curvature | $R^{-1}(U/R)x^2$ and $R^{-4}x^4$ |
| Fast curvature and density corrections | $R^{-1}$ times fast polynomials of degree at most two, and higher terms beginning at $R^{-5/2}$ |

For the child-curvature line, expand $F(U+\delta U)-F(U)$ using its quadratic polynomial identity; it is $O(Uz^2/R)+O(z^4/R^2)$. The fast-odd term $R^{-3/2}xF_{\rm child}$ is retained. It is not estimated by an unrestricted $|U|^2$ multiplier, and it need not be absorbed into a different selected oscillator.

Consequently the exact intrinsic charge can be written on this tube as

$$
\mathcal Q^{\rm int}=E+s+\mathcal R_{\rm int},
\tag{11}
$$

where $E$ is the actual selected linear fast oscillator in the full-background linear identification and $s$ is the complete ordinary slow charge. Write $\|f\|_{X_k}=\|(1+\mathcal N_B+\mathcal N_F)^kf\|$ for the moving bosonic and fermionic excitation norms. For each fixed $k$ there is a finite $q=q(k)$ such that

$$
\boxed{
\|\mathcal R_{\rm int}\chi_f\psi\|_{X_k}
\le C_{N,k}\left[
R^{-1}\|\psi\|_{X_{k+q}}
+R^{-3/2}\sum_{Z\in\{p_b,F\}}\|Z\psi\|_{X_{k+q}}
\right].
}
\tag{12}
$$

Here $\chi_f$ is a native fast cutoff inside a fixed larger fast tube. This estimate includes its coefficient derivatives. To see the weight control, write the coefficients as bounded smooth functions of $\bar b$ and $x/R^{3/2}$ multiplying the polynomial types in the table. Commuting a fixed number of creation/annihilation operators through those functions differentiates them in $x$, gaining $R^{-3/2}$ each time. Their cutoff extensions have the same derivative bounds. A finite loss of excitation weights therefore controls them by the displayed polynomial orders. Exact rational coefficients are not claimed to have finite excitation bandwidth.

The geometric direct compression also has a necessary cancellation. The apparent term $R^{-2}U$ from the mean child shift is absent: at scalar children, the Gaussian mean of the shifted child matrix is a scalar color matrix and vanishes on traceless projection. Its first noncentral mean is $O(U/R^3)$, so insertion in the child curvature costs $O(U^2/R^3)$. This is the actual mean-traceless-child identity in the intrinsic comparison, not an assumption that a norm-sized shift has zero mean. The linear spin-mixing curvature term in the table has zero compression by fast parity. The scalar orbit/density cancellation and central zero-Berry phase are retained as well.

Put $A=J^*\mathcal Q^{\rm int}J$, identifying the retained fast line with the full slow space. It follows, on the actual cutoff child column, that the direct retained output differs from its ordinary slow output by

$$
\begin{aligned}
\|(A-s)(\Omega_{c,L}f)\|
\le C_N R^{-3}\bigl(\|f\|+\|p_Cf\|\bigr)
+C_NR^{-4}\||U|^3\Omega_L\|\,\|f\|,
\end{aligned}
\tag{13}
$$

with the child graph constants understood. Terms $R^{-3}p_U\Omega_L$, $R^{-3}F\Omega_L$ and $R^{-3}Up_U\Omega_L$ are bounded by (6). The last term accounts for the analytic child remainder on the fixed small tube. This estimate needs no cubic cancellation on a high-frequency input.

## Moving joint inverse

For the high piece choose a constant selected spinor basis on each sufficiently small angular cell, balanced at its center. The fast gap persists across that cell. There is no moving-spinor adjoint issue in this part of the construction. Low-frequency rows may still use the smooth adjoint frames of the previous construction.

Let $P=JJ^*$ be the actual selected intrinsic fast vacuum and $Q=1-P$. Complete the background coefficients of $E$ outside a larger slow tube by the gauge-equivariant saturation of [the moving inverse construction](binary-joint-background.md#complete-space-realization), leaving $s$ unchanged. A smooth angular freezing outside the larger cell is included in this auxiliary completion. Inside all source and correction supports, the coefficients are the actual moving coefficients; neither the center nor the fast oscillator is frozen there. The self-adjoint normal realization is

$$
B=Q(E+s)Q
\tag{14}
$$

on the residual-gauge-equivariant Hilbert space. The complete-space realization and bounded off-diagonal subtraction in the cited construction give this operator its domain. Its gap and weighted graph estimates remain valid for the intrinsic linear fast identification: it has the same uniform fast gap and coefficient-derivative bounds, so the same commutator and completion proof applies.

In particular, with $\psi=\chi B^{-1}r$ and a slow cutoff supported in the physical matching region,

$$
\begin{aligned}
\|\psi\|_{X_k}&\le C_{N,k}R^{-1/2}\|r\|_{X_{k+q}},\\
\|E\psi\|_{X_k}+\|s\psi\|_{X_k}
&\le C_{N,k}\|r\|_{X_{k+q}},\\
\sum_{Z\in\{p_b,F\}}\|Z\psi\|_{X_k}
&\le C_{N,k}\|r\|_{X_{k+q}}.
\end{aligned}
\tag{15}
$$

The last line does not follow merely from the norm of a selected slow charge. It uses the actual local slow-square inequality in [the mixed graph note](binary-joint-regularity.md#local-slow-derivative-with-gauss-retained), equation (22), whose left side contains both the kinetic form and the positive child curvature form. On the present tube, its Yukawa and fast-Gauss allowances are $\Lambda,\beta=O_N(R)$. Its exact residual constraint is $G_s\psi=-G_f\psi$. Thus those allowances multiply the $O(R^{-1})$ squared inverse norm or the controlled fast graph, and give the last line of (15). Apply the same calculation to fixed excitation weights, using the hierarchy of [the retained-charge note](binary-retained-charge.md). The scalar curvature multipliers commute with fast annihilators, so their weighted estimate accompanies the weighted momentum estimate. No intermediate normal response is declared a child singlet.

Combining (12) and (15), and including the bounded differentiated-vacuum row $PsQ$, gives

$$
\boxed{
\|Q\mathcal R_{\rm int}\chi B^{-1}r\|_{X_k}
\le C_{N,k}R^{-3/2}\|r\|_{X_{k+q}},
\qquad
\|G\chi B^{-1}r\|
\le C_NR^{-3/2}\|r\|_{X_q},
}
\tag{16}
$$

where $G=P\mathcal Q^{\rm int}Q$. These are actual localized graph maps with no slow derivative of $r$ on the right. The finite weight loss is paid by choosing sufficiently many source weights before the two corrections below.

The inverse is nonlocal, but its localization is controlled. Scalar slow weights commute with the fast projection and excitation weights; conjugation changes $B$ by its slow Clifford symbol times the weight gradient. The gap allows gradients $c_N\sqrt R$. A distance $c_NR$ to a nested cutoff collar therefore gives $e^{-c_NR^{3/2}}$ in the weighted inverse and graph bounds. This is the moving Agmon estimate, not a frozen denominator.

For the fast cutoff, the source has every fixed excitation weight, and the weighted inverse estimates give every fixed finite set of corresponding output weights. The collar $|z|\asymp a_NR$ has scaled radius $|x|\asymp R^{3/2}$. Markov bounds with those weights make its norm and actual cutoff commutator smaller than any prescribed inverse power. Fix enough weights for the stated precision. The coefficients outside the native fast tube may be smoothly extended for these estimates; after the final physical cutoff no output uses the auxiliary extension.

## High-frequency lift

Take the physical input $u=\Gamma_M\Omega_{c,L}f_{\rm hi}$ in one intrinsic cell. Let

$$
r_0=Q\mathcal Q^{\rm int}Ju,
\qquad
\psi_0=\chi_1B^{-1}r_0,
\qquad
r_1=Q\mathcal R_{\rm int}\psi_0,
\qquad
\psi_1=\chi_2B^{-1}r_1.
\tag{17}
$$

The two nested slow cutoffs have fixed margins inside the matching region. The source class just proved and (5) give, for every fixed required excitation weight,

$$
\|r_0\|_{X_k}
\le C_{N,k}R^{\gamma-2}\|\varphi\|_{H^1}.
\tag{18}
$$

Indeed the moving-vacuum and quadratic fast sources are $R^{-1}\|f_{\rm hi}\|$. The reconstructed momentum and spin-mixed child-curvature sources are bounded by $R^{-3/2}(\|Z\Omega_L\|\|f_{\rm hi}\|+\|p_Cf_{\rm hi}\|)$. All required child norms are bounded by (6). The exact intrinsic source can have infinite fast bandwidth, but Gaussian calculus and the coefficient seminorms in (10)--(12) bound every fixed $X_k$ as in (18).

The actual localized lift is

$$
\Phi_{\rm hi}=Ju-\psi_0+\psi_1.
\tag{19}
$$

Its normal output is $Q\mathcal R_{\rm int}\psi_1$ plus the explicitly controlled cutoff commutators. Equation (16), applied twice, gives

$$
\|Q\mathcal Q^{\rm int}\Phi_{\rm hi}\|
\le C_NR^{\gamma-5}\|\varphi\|_{H^1}
+O(R^{-K})\|\varphi\|_{H^1}
\tag{20}
$$

for any preselected finite $K$ after fixing the excitation budget. The leading retained return satisfies

$$
\|G\psi_0\|+\|G\psi_1\|
\le C_NR^{\gamma-7/2}\|\varphi\|_{H^1}.
\tag{21}
$$

The direct compression (13), the child cutoff and the dilation contribute smaller terms: its first contribution is $O(R^{\gamma-4})$, and its analytic remainder is $o(R^{\gamma-2-s})$. The intrinsic child cutoff varies with $c$; its center derivative remains $o(R^{-1-s})$, multiplied here by the additional high-piece $L^2$ gain. These are all actual first-order source estimates. No second center derivative of $f_{\rm hi}$ has been taken.

The selected target is replaced by $J_{\mathrm{ref}}$ in this same intrinsic chart using the quadratic normal jet $\Delta_2$ of their difference. Its normal target source is

$$
t=\Delta_2\bigl(\Omega_{c,L}D f_{\rm hi}\bigr),
\qquad \|t\|_{X_k}\le C_NR^{-3}\|\varphi\|_{H^1}.
\tag{22}
$$

Append $\chi B^{-1}t$, rather than a fast inverse followed by a slow Taylor expansion. Its physical remainder and retained feedback are $O(R^{-9/2})$ by (16). The cubic target-jet tail is $R^{-4}\||U|^3\Omega_L\|\|\varphi\|_{H^1}=o(R^{-1-s})\|\varphi\|_{H^1}$. Normalization and the common radial child phase make the quadratic target jet normal, as in the existing same-chart target lemma.

The resulting high-frequency lift therefore has the same global intrinsic target as the low one and satisfies

$$
\boxed{
\|\mathcal E_{\rm hi}\|
\le\left[o(R^{-1-s})+C_NR^{\gamma-7/2}\right]
\|\varphi\|_{H^1}.
}
\tag{23}
$$

It never passes the high-frequency profile through an axial-to-intrinsic coordinate Taylor formula.

## Global weak equation

Choose $\gamma=1/4$. Equations (9) and (23) then give (3). The target is the same intrinsic $J_{\mathrm{ref}}\Omega_{c,L(c)}$ used previously, so adding the two lifts corresponds to the exact decomposition (4). A finite angular partition is allowed: low-frequency selected adjoint rows use the exact frame identity, while high-frequency rows use constant bases within their cells. Both return to the laboratory rows on the common target. Derivatives of the partition cancel in their sum and are already covered by (5) in the input estimates.

All normal corrections are localized before pairing with the actual parent zero mode. The moving inverse collar terms and native fast commutators have been bounded in their physical graph; there is no omitted boundary flux. The support lies in a fixed enlarged shell $c_NR\le\rho\le C_NR$, with the same finite-overlap property as before. Pairing the physical intertwining estimate with $Q_\alpha\Psi_N=0$ and using Cauchy--Schwarz gives (2).

In scaled variables, the strengthened source estimate is

$$
\|R^{11/2}(D_\alpha a)(R\,\cdot)\|_{H^{-1}(\mathcal A_1)}
\le\varepsilon_RR^{-s}\sqrt{M_R}.
\tag{24}
$$

If the parent has a position moment $p_0<5$, then the right side has a finite squared dyadic weight $R^q$ whenever $q\le p_0+2s$. In particular $9<q<19/2$ is available by taking the accepted moments sufficiently close to their allowed endpoints. This is an $H^{-1}$ source estimate suitable for the actual $L^2$ Dirac reconstruction, rather than only a smoothed flux test.

No rank-uniform conclusion is drawn from the fixed-rank coefficient, graph, saturation or cutoff constants. The construction supplies row-dependent test lifts with one common output; it does not construct a common physical input for all charges or a positive spectral atom.

## Provenance

The unit entry was reread in full for this batch. The forum is closed, no partner is used, and no other unit or `AGENTS2.md` was read. The Markdown style skill is applied. The joint-inverse helper derived the fixed-rank weighted momentum/curvature graph maps and the two-response high-frequency estimate. This note supplies the compact frequency decomposition, exact intrinsic first-order coefficient class, direct-compression cancellation accounting, low-frequency coordinate budget and their global combination. The accepted slice formula, established moving inverse and previous actual intrinsic comparison are used as inputs; unchanged arguments are not independently re-audited.

The equation-tag, display-delimiter, local-link and whitespace checks passed. These are documentation checks, not an independent proof audit. This is a new derivation, pending independent review. Only this new note belongs to this route; no existing note, shared metadata or commit was changed.
