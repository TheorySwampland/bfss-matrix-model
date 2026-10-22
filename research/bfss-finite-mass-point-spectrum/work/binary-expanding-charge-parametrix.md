# Expanding-child charge parametrix

## Result

The finite normal expansion can be estimated on an actual child zero mode with an expanding cutoff. At fixed rank, the known position moments below five suffice. No additional position moment, child gap, or bounded inverse of the complete normal charge is needed.

Let $\Omega$ be a physical common child zero mode, fix

$$
2<s<\frac52,\qquad \|\langle U\rangle^s\Omega\|<\infty,
\qquad L=\delta_N R,
\tag{1}
$$

where $\delta_N>0$ is a sufficiently small fixed physical tube radius. The exponent $2s$ is a position moment already supplied by [the ground-measure result](ground-measure.md). All constants below may depend on the fixed rank and this zero mode.

On a fixed gapped physical binary chart, an exact moving-fast representation and five finite normal correction terms give

$$
\boxed{
\|\mathsf Q\mathcal L_Ru-J\mathcal S_{4,R}u\|
=o(R^{-1-s})\|\varphi\|_{H^6}
}
\tag{2}
$$

for the child-cutoff packets specified below. Here $\mathsf Q$ is an actual selected physical charge, or the actual adjoint of a smoothly selected row; $\mathcal S_{4,R}$ is its explicitly ordered retained differential operator, not a frozen Hamiltonian. The finite recurrence, its domain, and its remainder are established in this note. Its retained remainder after its complete cubic coefficient obeys the same bound.

When the chart and retained identification are matched to [the cubic factorization](binary-cubic-charge-factorization.md), applying its actual child dilation yields the local intertwining estimate

$$
\boxed{
\mathsf Q_a\mathcal T_{a,R}\varphi_R
=J_a\Omega_{c,L}\,D(v_a)^*\varphi_R
+o_{L^2}(R^{-1-s})\|\varphi\|_{H^6},
\qquad \varphi_R(c)=R^{-9/2}\varphi(c/R).
}
\tag{3}
$$

The notation in (3) uses adjoint selected rows; for a fixed selected charge it reduces to the ordinary self-adjoint center charge. A finite quadratic-jet correction can replace the targets $J_a$ by one chosen selected target in the same chart at the same precision. The input lifts may depend on the row; no common physical sixteen-charge input is asserted.

The error exponent $1+s$ can approach $7/2$ from below and is strictly greater than three. This removes the expanding-child graph obstruction to the amplitude precision. It does not by itself identify a fixed-axis chart with a direction-adapted chart at cubic order, perform angular gluing, or prove a nonzero asymptotic amplitude. Those are separate physical-coordinate questions. In particular, the axial coefficient calculation is not silently promoted to an unmatched open angular chart.

## Actual child graph

Use all real scalar curvature components $F_A(U)$ and all momenta $p_j=-i\partial_j$ as letters, and write

$$
H_M=\frac12\left(\sum_jp_j^2+\sum_AF_A^2\right)+Y(U),
\qquad Z\in\{p_j,F_A\},\qquad W_k=Z_1\cdots Z_k.
\tag{4}
$$

Fixed normalization factors can be included in the definition of $F_A$. Each $F_A$ is quadratic, $Y$ is a finite Hermitian matrix linear in $U$, and $Y\ge-C_N\langle U\rangle$. The equation $H_M\Omega=0$ is used as the actual ambient differential equation obeyed by the physical state.

For every fixed integer $k\ge0$, there are nested enlarged shells for which

$$
\boxed{
\sum_{|W|=k}\|W\Omega\|_{\{T\le\langle U\rangle\le2T\}}^2
\le C_{N,k}T^k
\|\Omega\|_{\{c_kT\le\langle U\rangle\le C_kT\}}^2,
\qquad T\ge1.
}
\tag{5}
$$

The constants $c_k,C_k$ depend on the fixed word length. The enlarged dyadic shells retain finite overlap.

Here is a local proof that does not assume a global higher derivative domain. Local elliptic regularity first makes the zero mode smooth. The polynomial commutators have the form

$$
[H_M,p_j]=\sum_A O(\langle U\rangle)F_A+O(1),
\qquad
[H_M,F_A]=\sum_j O(\langle U\rangle)p_j+O(1).
\tag{6}
$$

In the second identity derivatives may initially be written on either side of their linear coefficients. Reordering introduces only constant coefficients and shorter words. The same is true in $[H_M,W_k]$: it is a finite sum of words of length at most $k$ with coefficients bounded by $C_{N,k}T$ on an enlarged shell. Matrix factors from $Y$ are constant after differentiation and do not change this assertion.

Apply the localized energy identity to $\chi W_k\Omega$, use $H_MW_k\Omega=[H_M,W_k]\Omega$, and move the linear Yukawa bound to the right. Cauchy--Schwarz and $|\nabla\chi|\le C/T$ give

$$
E_{k+1}(\text{inner})^2
\le C_{N,k}\left(T E_k(\text{outer})^2
+\sum_{j<k}T E_j(\text{outer})^2
+T^{-2}E_k(\text{outer})^2\right).
\tag{7}
$$

Here $E_j$ denotes the square sum of the relevant length-$j$ word norms. Induction with a fixed finite sequence of nested cutoffs proves (5). This argument needs the lower bound on the actual matrix Yukawa multiplier, not positivity of $H_M$ on each differentiated vector. Individual words need not be child singlets. Thus no Gauss term has been removed by declaring an intermediate vector physical.

Let $\Omega_L=\chi(U/L)\Omega$, with a smooth radial cutoff equal to one near the origin. Dyadic summation of (5) proves, for every fixed $a\ge0$ and $k$,

$$
\boxed{
\|\langle U\rangle^aW_k\Omega_L\|
\le C_{N,a,k,s}\|\langle U\rangle^s\Omega\|
L^{(a+k/2-s)_+}.
}
\tag{8}
$$

There is no logarithmic loss when $a+k/2=s$: the square sum is then bounded directly by the weighted position norm. If $a+k/2>s$, the bound is $o(L^{a+k/2-s})$. Split the dyadic sum at a fixed large child radius, use the vanishing weighted tail on the outer part, and then send that fixed radius to infinity to obtain this improvement. Terms in which a momentum differentiates $\chi(U/L)$ have better powers and obey the same estimate.

The same statement holds for interleaved coordinate factors of total degree $d$, replacing $a+k/2$ by $a+d+k/2$. The elementary accounting is

$$
\operatorname{cost}(U)=1,\qquad
\operatorname{cost}(p)=\operatorname{cost}(F)=\frac12.
\tag{9}
$$

The commutator $[p,U]$ lowers the cost, while $[p,F]=O(U)$ preserves it. Consequently a finite operator word with coefficient $R^{-b}$ and cost $q$ has cutoff bound $O(R^{-b+(q-s)_+})$ when $L=\delta_NR$, with little-$o$ when $q>s$.

In particular the first four unweighted word norms are bounded, while

$$
\|W_5\Omega_L\|=o(L^{5/2-s}),\qquad
\|W_6\Omega_L\|=o(L^{3-s}).
\tag{10}
$$

This is the precise higher graph input used below. It follows from a position moment below five, rather than assuming a fifth or sixth unweighted graph norm.

The exact charge cutoff identity gives

$$
\|Q_{M,\alpha}\Omega_L\|
=2^{-1/2}\||\nabla\chi_L|\Omega\|
=o(L^{-1-s}).
\tag{11}
$$

By contrast, the strong Hamiltonian cutoff residual is in general only $o(L^{-1/2-s})$. A stronger strong-Hamiltonian residual is not inferred from (11).

## Dilation domain

The graph estimate also strengthens the actual domain of the cubic primitive. For fixed $\omega$, the anisotropic dilation $A(\omega)$ obeys

$$
\boxed{A(\omega)\Omega\in D(H_M^2).}
\tag{11a}
$$

First, $A(\omega)\Omega\in L^2$ follows from the cost-$3/2$ bound for $Up\Omega$. The commutator $[Q_{M,\alpha},A(\omega)]$ is a constant-Clifford linear combination of the letters $p,F$. Since $Q_{M,\alpha}\Omega=0$, for $1\le m\le4$ its distributional iterates satisfy

$$
Q_{M,\alpha}^{\,m}A(\omega)\Omega
=Q_{M,\alpha}^{\,m-1}[Q_{M,\alpha},A(\omega)]\Omega.
\tag{11b}
$$

The right side is a finite sum of $m$-letter words and is in $L^2$ by (8), since $s>2$. Apply the accepted manuscript's [minimal and maximal domain lemma](../input/openai/threshold-bound-state/sections/02-algebra.tex), label `lem:domains`, successively to these four distributional iterates. The dilation commutes with the child Gauss action, so the iterates remain in the physical realization where $Q_{M,\alpha}^2=H_M$. This proves (11a) in the closed domain, rather than only as a formal commutator statement. It uses the source version at commit `adc7f12` specified in [the input authority](../input/README.md).

In particular $H_MA(\omega)\Omega$ is an actual strong $L^2$ source. Its expression contains two-letter words, so $\langle U\rangle^aH_MA(\omega)\Omega\in L^2$ for every $a<3/2$, using the available moments arbitrarily close to five. This conclusion does not assert $A(\omega)^2\Omega\in L^2$.

## Moving fast coefficient class

All operators in this section are the actual density-conjugated physical slice operators. The input is the accepted manuscript's [exact slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), together with the selected Gaussian construction in [the moving graph note](binary-joint-regularity.md). The slow tube has a fixed gap margin, $r\asymp R$ and $|U|\le2\delta_NR$.

Choose a smooth unitary fast representation that sends the actual selected Gaussian and sea to one fixed vacuum $\Omega_f$. This can be made using the positive Gaussian covariance and Kato transport of its fermion polarization; no oscillator-frequency eigenbasis is needed. The representation includes the fast dilation $z=r^{-1/2}x$. Its infinitesimal slow changes are quadratic fast operators. Let $P=|\Omega_f\rangle\langle\Omega_f|$ and $Q=1-P$ in this representation.

The exact selected physical charge has the form

$$
\boxed{
\mathsf Q
=E+s+R^{-1}\mathsf A_0
+R^{-3/2}\sum_h\mathsf A_{1,h}p_h
+R^{-5/2}\mathsf A_2.
}
\tag{12}
$$

Powers of $r/R$ are incorporated into the coefficients. $E=R^{1/2}\widehat E$ is the actual moving linear fast charge. The coefficient operators $\mathsf A_j$ have bounded finite fast bandwidth on every fixed occupation space. They are smooth matrix functions of $U/R$ and the center coordinate $c/R$ on the chart, and each physical slow derivative of a coefficient costs $R^{-1}$. The coefficients may act on the full slow Clifford module.

For clarity, every term of the exact slice has a place in (12).

* The slow kinetic and full ordinary child curvature form $s$.
* The slow derivative of the Gaussian, sea and fast dilation is quadratic in fast creation and annihilation operators and belongs to $R^{-1}\mathsf A_0$.
* The $[z,z]$ vertex, the complete orbit-spin term, and the half-density term belong to the same $R^{-1}\mathsf A_0$ class.
* The exact reconstructed momentum is $R^{-3/2}\mathsf A_1p_h$. Its action on the moving fast representation adds $R^{-5/2}\mathsf A_2$.

These are exact classes, not a Taylor replacement of the physical operator. Gaussian inverse and square-root matrix functions are analytic on the fixed tube. Their derivatives have the stated bounds because each child insertion enters as $U/R$ and the relevant matrix spectra stay uniformly away from zero at fixed rank. The same argument applies to every fixed finite number of derivatives needed here.

The fast vacuum relation forces the linear charge to have creation--fermion-annihilation and annihilation--fermion-creation terms. Therefore $E$ preserves total fast occupation. Its normal inverse

$$
e=E^{-1}Q
\tag{13}
$$

is an actual fiberwise inverse. On each fixed finite occupation space it has norm $O_N(R^{-1/2})$, its slow derivatives cost one further inverse radius, and it preserves finite occupation. This follows from the fast gap and finite-dimensional matrix inversion on that space. It does not assert invertibility of the complete differential normal block $Q\mathsf QQ$.

Fast parity is retained exactly: $E$ is odd; $s$ and $\mathsf A_0$ are even; $\mathsf A_1$ and $\mathsf A_2$ are odd. Hence the actual normal source has the form

$$
C:=Q\mathsf QP
=R^{-1}c_0+R^{-3/2}\sum_hc_{1,h}p_h+R^{-5/2}c_2,
\tag{14}
$$

where $c_0$ is fast-even and the other two terms are fast-odd. The retained row $G=P\mathsf QQ$ has the corresponding ordered coefficient class. For a fixed self-adjoint selected charge $G=C^*$; the construction below does not require this equality.

Every operation used to define the exact fast representation and the fiber inverse is residual-gauge-equivariant. The finite recurrence therefore preserves the full physical Gauss constraint. The complete slow charge continues to act on all intermediate vectors; its square is never replaced by a separate child-singlet Hamiltonian.

## Finite normal recurrence

Set

$$
B=Q(\mathsf Q-E)Q,\qquad A=P\mathsf QP,
\tag{15}
$$

and, with all factors kept in their displayed order, define

$$
\begin{aligned}
v_4[u]&=-\sum_{j=0}^4(-eB)^j eCu,\\
\mathcal L_Ru&=Ju+v_4[u],\\
\mathcal S_{4,R}u&=Au-G\sum_{j=0}^4(-eB)^j eCu.
\end{aligned}
\tag{16}
$$

The symbol $J$ restores the actual moving vacuum when returning from the fixed fast representation. Because each term contains finitely many slow derivatives and finitely many fast occupations, (16) is a concrete vector on smooth compact cutoff data. There is no nonlocal slow inverse, Neumann convergence assumption, or unknown slow boundary value.

The normal equation telescopes exactly:

$$
\boxed{
Q\mathsf Q\mathcal L_Ru
=-B(eB)^4eCu,
\qquad
P\mathsf Q\mathcal L_Ru=J\mathcal S_{4,R}u.
}
\tag{17}
$$

Take $u$ to be a normalized radial cutoff of $\Omega$, optionally acted on by the actual small child dilation, tensored with $\varphi_R$. Insert (12)--(14) into the last normal word. Its largest terms have five complete slow factors acting on the even source, or six slow momentum/curvature letters after the derivative in the odd source. The resulting estimate is

$$
\begin{aligned}
\|B(eB)^4eCu\|
\le C_N\Bigl[&R^{-7/2}\sum_{k\le5}\|W_k\Omega_L\|\\
&+R^{-4}\sum_{k\le6}\|W_k\Omega_L\|\Bigr]\|\varphi\|_{H^6}
+O_N(R^{-4})\|\varphi\|_{H^6}.
\end{aligned}
\tag{18}
$$

The harmless lower terms include derivatives of the moving coefficients. This estimate can be checked term by term using the exact coefficient class: replacing an $s$ by $R^{-1}\mathsf A_0$ removes a slow letter and improves the inverse-radius power; replacing it by the reconstructed derivative adds $R^{-3/2}$ without increasing its differential order; differentiating a coefficient adds $R^{-1}$ and removes a slow derivative from the input. Finite fast bandwidth keeps the oscillator constants finite throughout this fixed number of operations. Center derivatives of the packet cost $R^{-1}$ and are bounded by its displayed scaled Sobolev norm.

Equations (10) and (18), with $L=\delta_NR$, give

$$
\|B(eB)^4eCu\|=o(R^{-1-s})\|\varphi\|_{H^6}.
\tag{19}
$$

This proves the actual normal remainder in (2). The leading correction also gives $\|\mathcal L_Ru-Ju\|\le C_NR^{-3/2}\|\varphi\|_{H^6}$.

## Retained remainder

The cubic calculation is now applied to the finite differential operator in (16), where its omitted terms can be bounded on the actual expanding support. No infinite inverse expansion is used.

The following count lists the first possible retained term for each $j$ in (16), after fast parity is applied. The number of slow letters includes derivatives in the endpoint sources.

| $j$ | First retained term | Relevant remainder |
| --- | --- | --- |
| $0$ | Even--odd cross, $R^{-3}$ with one momentum | $R^{-4}U Z$ and $R^{-4}$ after the leading coefficient |
| $1$ | Even--even slow insertion, $R^{-3}$ with one slow letter | $R^{-4}U Z$, $R^{-4}W_{\le3}$ and lower words |
| $2$ | Even--odd source pair, $R^{-4}W_{\le3}$ | Already beyond cubic |
| $3$ | Even--even source pair, $R^{-4}W_{\le3}$ | The odd--odd pair is $R^{-5}W_{\le5}$ |
| $4$ | Even--odd source pair, $R^{-5}W_{\le5}$ | Already beyond cubic |

An insertion of $\mathsf A_0$ or $\mathsf A_1$ has at least the additional inverse-radius cost visible in (12), and does not create an omitted larger term. In particular the apparently larger even--even $j=0,2,4$ terms vanish by parity. All child derivatives generated in normal ordering are included in the table.

For the direct compression, the actual analytic coefficient has the uniform Taylor remainder

$$
\left\|\left(V_{\rm comp}-R^{-3}V_{{\rm comp},3}\right)u\right\|
\le C_NR^{-4}\||U|^3\Omega_L\|\,\|\varphi\|.
\tag{20}
$$

This uses its complete quadratic child jet and the convergent matrix-function bound on $|U|/R\le2\delta_N$. It is not an operator-norm Taylor assertion on unrestricted child configurations. The radius and angle dependence of the coefficient is kept in $V_{{\rm comp},3}$.

The $UZ$ terms are bounded uniformly by (8), since their cost is $3/2<s$. The first three-letter graph norms are bounded as well. Equation (20) is $o(R^{-1-s})$, because $\||U|^3\Omega_L\|=o(L^{3-s})$. All subsequent terms in the table have better powers. Thus

$$
\boxed{
\|\mathcal S_{4,R}u-(s+R^{-3}S_3)u\|
=o(R^{-1-s})\|\varphi\|_{H^6}.
}
\tag{21}
$$

Here $S_3$ is the complete actual coefficient in the same chart and retained frame. In a matched frame it is exactly the coefficient supplied by [the cubic factorization](binary-cubic-charge-factorization.md). The estimate proves its expanding-support remainder; it does not identify a different coordinate convention with that matched frame.

## Dressed child packet

Normalize $v_L=\chi(U/L)\Omega/\|\chi(U/L)\Omega\|$ and use the actual dilation from the cubic-factorization note:

$$
\Omega_{c,L}=\exp\left(i r^{-3}A(\omega)\right)v_L,
\qquad A(\omega)=A_e+\frac12A_\perp.
\tag{22}
$$

This is a unitary linear change of child coordinates. It preserves the child Gauss constraint and parity, and transforms the arrays $p$ and $F$ by bounded linear maps. Consequently (8)--(10) continue to hold uniformly for the small dilation parameters in (22). Its support remains inside the fixed physical tube after reducing $\delta_N$ once.

The exact coordinate-conjugation formula gives

$$
\left\|\left(Q_{M,\alpha}
+\frac{r^{-3}}i[Q_{M,\alpha},A(\omega)]\right)\Omega_{c,L}\right\|
\le o(R^{-1-s})+C_NR^{-6}.
\tag{23}
$$

The first term is the transformed exact cutoff error (11). The second uses only the bounded first graph norm of $v_L$. No $A^2\Omega$ domain is assumed. For the fixed annular cutoff $L=\delta_NR$, held constant while differentiating the center variable, the center derivative satisfies

$$
\|\nabla_c\Omega_{c,L}\|
\le C_NR^{-4}\bigl(1+\||U|p_Uv_L\|\bigr)
\le C_NR^{-4},
\tag{24}
$$

by the cost-$3/2$ estimate. Higher center derivatives needed in the finite recurrence obey its same counting: each differentiated dilation parameter costs at least one further inverse radius, while a new dilation generator contributes only the finite coordinate/word cost in (9).

For a single channel defined across shells, instead use $L(c)=\delta_N|c|$ and normalize $v_{L(c)}$ before applying the dilation. Every first center derivative of the cutoff is bounded by $C_NR^{-1}$ and supported where $|U|\asymp L(c)$. The weighted child tail and differentiation of the normalization therefore give $\|\nabla_cv_{L(c)}\|=o(R^{-1-s})$. Accordingly the replacement for (24) is

$$
\boxed{
\|\nabla_c\Omega_{c,L(c)}\|
\le C_NR^{-4}+o(R^{-1-s}).
}
\tag{24a}
$$

The second term in (24a) is the actual moving-cutoff cost and is not included in $O(R^{-4})$. More generally, the terms generated by $j\ge1$ center derivatives of the cutoff, followed by a weighted child word, have bound $o(R^{-j}L^{a+k/2-s})$ for $\langle U\rangle^aW_k$. This follows from (5) on the cutoff collar; normalization derivatives satisfy smaller bounds. Derivatives split between the cutoff and the dilation obey the same estimate with the additional inverse-radius factors from (24). These product-rule terms fit the finite recurrence and retained remainder above, while the leading slow center derivative contributes precisely the additional $o(R^{-1-s})$ in (24a). Thus (3) and the common-target correction remain valid for this variable cutoff.

For the graded slow charge, take the input child factor $\Gamma_M\Omega_{c,L}$, so the retained center target is $\Omega_{c,L}D\varphi_R$. The cubic $g s$ and center metric terms of the unnormalized reduction contribute $O_N(R^{-4})$ on a scaled packet. They need not be discarded as unrestricted slow operators, nor does this construction require performing a global Gram normalization. Equations (19), (21), (23), and (24) prove (3) whenever its cubic coefficient has been matched to the displayed dilation.

## Smooth adjoint row

A smoothly varying spinor basis must be treated with its actual adjoint. Let $v_a(\omega)$ be a smooth orthonormal spinor basis on a cell and define

$$
L_a=\sum_\beta v_{a\beta}(\omega)Q_\beta,
\qquad
\mathsf Q_a=L_a^*=\sum_\beta Q_\beta v_{a\beta}(\omega).
\tag{25}
$$

For an actual parent common zero mode, $\langle\Psi,\mathsf Q_a f\rangle=0$ exactly. The direct center connection from differentiating $v_a$ is retained in

$$
D(v_a)^*=\sum_\beta D_\beta v_{a\beta}(\omega).
\tag{26}
$$

Its direct slow part is of order $R^{-1}$ and commutes with $P$. Its reconstructed fast part is of order $R^{-5/2}$: the reconstructed principal coefficient is $R^{-3/2}$ and $\nabla_cv_a=O(R^{-1})$. Thus it lies in the exact $\mathsf A_2$ class in (12). Derivatives of $v_a$ in a normal cubic return add one inverse radius and are paid by the retained remainder. The normal recurrence uses the independent row $G=P\mathsf Q_aQ$; it never asserts that $L_a$ is self-adjoint or that $L_a^2=H$.

After a common target is obtained, the fixed-row weak equation follows without a connection loss. Testing row $a$ with $v_{a\beta}\varphi$ and summing gives the exact identity

$$
\sum_aD(v_a)^*(v_{a\beta}\varphi)=D_\beta\varphi.
\tag{27}
$$

Both orthogonality and its derivative are included in (27). This handles variation of the selected spinor basis. It does not replace the separate task of matching physical gauge charts.

## Common target in one chart

Suppose the selected vacuum columns $J_a$ share their constant and first child jets in the same actual chart and use the common radial child phase. Fix one target $J_0$. In the exact $a$-th fast representation, write the quadratic child jet of $J_0-J_a$ as $\Delta_{a,2}$. Normalization and the radial phase imply

$$
P\Delta_{a,2}=0,\qquad
\|\Delta_{a,2}\|\le C_NR^{-2}|U|^2,
\qquad
\|(J_0-J_a)-\Delta_{a,2}\|
\le C_NR^{-3}|U|^3.
\tag{28}
$$

The quadratic jet has finite fast occupation. In particular one need not apply the fiber inverse to an uncontrolled nonpolynomial difference of two Gaussians.

Append to the selected input lift the concrete correction

$$
w_a=e\Delta_{a,2}\bigl(\Omega_{c,L}D(v_a)^*\varphi_R\bigr).
\tag{29}
$$

Its leading normal output is precisely the quadratic target difference. Its slow return has largest cost

$$
R^{-7/2}\||U|^2W_1\Omega_L\|\,\|\varphi\|_{H^2}
=o(R^{-1-s})\|\varphi\|_{H^2},
\tag{30}
$$

since $2+1/2>s$. A derivative hitting the quadratic coefficient lowers its child degree and costs no larger power. The $R^{-1}\mathsf A_0$ return and the reconstructed derivative return are smaller. The retained row on (29) begins at $R^{-9/2}|U|^2$ and is smaller as well. Finally the omitted target jet is

$$
R^{-4}\||U|^3\Omega_L\|\,\|\varphi\|_{H^1}
=o(R^{-1-s})\|\varphi\|_{H^1}.
\tag{31}
$$

Thus the corrected selected lifts have one target $J_0\Omega_{c,L}$, with the same error as (3). This is a common output statement for row-dependent tests. It is not a common physical input annihilated approximately by all sixteen charges.

## Physical cutoff and scope

The center test is supported with fixed margin inside its shell and chart; the child cutoff lies with fixed margin inside the spectral tube. The recurrence is differential in the slow variables, so it does not introduce a slow boundary collar or an unknown slow boundary flux. A physical fast cutoff at $|z|\le aR$ may be applied after all finitely many terms have been formed. Each term has fixed finite occupation, the Gaussian has width $R^{-1/2}$, and its cutoff error and actual charge commutator are bounded by a polynomial times $e^{-c_NR^3}$. The reconstructed derivative and density terms remain those of the exact physical chart throughout this cutoff step.

The positive full-child Hamiltonian normal inverse of [the transport note](binary-effective-channel-transport.md) remains available for subsequent Hamiltonian completion. It is unnecessary for (17)--(21). In particular, no strong Hamiltonian error is inferred by differentiating an $L^2$ charge remainder without an estimate. The first Hamiltonian graph correction of a nonzero retained charge target has its own normal return; it cannot be silently omitted when changing observations.

For an actual parent zero mode with an available position moment $p_0<5$, the local charge error in (3) is sufficient for a dyadic amplitude-source budget whenever

$$
1+s>\frac{11-p_0}{2}.
\tag{32}
$$

For example any child $s$ close enough to $5/2$ and parent $p_0$ close enough to five meet this condition. Applying that budget globally still requires the matched physical angular target and the corresponding global weak equation. Neither (32) nor the finite parametrix proves that the limiting amplitude is nonzero or supplies a rank-uniform natural starting radius.

## Provenance

The unit's [entry](../ENTRY.md) was reread in full. The forum is closed, there is no partner unit, and no other unit or `AGENTS2.md` was read. The Markdown style skill is used. The weighted-child helper derived the local all-word estimate, cutoff powers, and their domain consequences. This note supplies the exact coefficient class, finite recurrence, retained parity budget, adjoint-row convention and quadratic-jet target correction. The accepted slice formula, the existing moving Gaussian construction and the published cubic coefficient are inputs; their unchanged proofs are not re-audited.

The result is new exploration, pending independent review. The new note's equation-tag, display-delimiter, local-link and whitespace checks passed. These are documentation checks, not independent mathematical review. Only this new note was written by this route; no existing source, status file, historical batch or commit was changed.

## Angular continuation

The companion [intrinsic gluing](binary-intrinsic-channel-gluing.md) supplies the separate physical chart identification, retaining its genuine normal connection in the recurrence above. Together the notes give a global common-output weak equation with an $H^8$ test norm. The [smoothed amplitude theorem](binary-smoothed-channel-amplitude.md) derives its cutoff-independent quadratic flux limit for actual parent/child zero modes. No common physical input graph, nonzero amplitude or rank-uniform conclusion is added.
