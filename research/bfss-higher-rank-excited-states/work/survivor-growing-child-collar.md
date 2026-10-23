# Survivor growing child collar

Date: 2026-10-23. Batch: 089. The [entry](../ENTRY.md) was read in full. On the complete SU(2) ordinary high-row spectral window, a child collar of radius $K(R)=D R^{2/3}$ makes the physical child-localization source exponentially small with any prescribed fixed rate, while $K(R)/R\to0$. The exact nonlinear normal band and the existing second physical graph admit uniform estimates on this growing support after their child dependence is kept as a fixed polynomial weight. The common scalar child quartic must be canceled before the fast inverse is estimated.

This closes the fixed-child-cutoff obstruction for the stated prepared high-row point sector. It does not prove that the full effective coefficient Hamiltonian preserves that sector or that a physical state stays in the survivor tube. The internal physical source remains of order $R^{-2}$ and is still nonintegrable on $r(t)\asymp\log t$. No further fixed-power correction is constructed.

## Exact child window

Retain precisely the reducing projection of the accepted [spectral-window Agmon theorem](su2-high-row-spectral-window-tail.md):

$$
\Pi_>=\mathbf1_{\{\text{ordinary type }\mu_2>2\}},\qquad
P_L=\mathbf1_{[0,8L]}(H_2|_{\operatorname{Ran}\Pi_>}),
\qquad L\ge1.
\tag{1}
$$

Here $L$ is fixed as $R\to\infty$. The complete window is finite dimensional, includes all its angular labels and multiplicities, and is reducing for the exact child evolution. The new [fixed weighted collar graph](su2-high-row-collar-graph.md) extends the accepted derivative orders by local elliptic bootstrap. In particular every fixed weighted derivative norm through the orders used below is bounded on $P_L$, uniformly in time after $e^{-itH_2}P_L$.

For a cutoff $\chi_K(B)=\chi_*(B/K)$ equal to one on $|B|\le K$ and supported in $|B|<2K$, that note proves, for each fixed weight and derivative order, a polynomial prefactor times

$$
\exp\left[-c\bigl(K-C_0(1+L)\bigr)^{3/2}\right]
\tag{2}
$$

for the derivative collar of $P_L$ and for $[H_2,\chi_K]P_L$. Taking four derivatives of the latter requires five child derivatives; these are included. No derivative is commuted through the sharp spectral projection. The bounds hold as operator norms on the complete window and remain valid with arbitrary spectator entanglement.

The unrestricted positive child point subspace below a finite ceiling is only known to be Schwartz by the [general positive-eigenfunction theorem](su2-positive-eigenfunction-decay.md). That result supplies no rate comparable to (2). The conclusions below are therefore not asserted on all child point states.

## Uniform normal band on a small cone

Choose a sufficiently small fixed $\varepsilon>0$ and work in

$$
R<r<2R,\qquad |B|<\varepsilon R,\qquad
m=\sqrt{3/2}\,r.
\tag{3}
$$

The normal band contains all neutral Clifford components, before imposing (1) on a coefficient. Its uniformity on (3) follows directly from the complex neighborhood already established in [analytic child dependence](nonlinear-affine-analytic-child.md), using the real base point $B_0=0$: the ball of radius $c m$ contains (3) after decreasing $\varepsilon$. The contour, normal moment estimates, finite base derivatives and normalized column are therefore uniform on this whole real cone. No constant denoted $C_K$ is silently evaluated at a growing $K$.

For the complete affine fiber $H_a$, set

$$
\widehat H_a=H_a-V(B),\qquad
\widehat A=A-V(B)I,
\qquad A=I^*H_aI.
\tag{4}
$$

Here $V(B)$ is the scalar child quartic and $I$ is the exact normalized nonlinear band column. The spectrum of the retained part of $\widehat H_a$ lies in $[-C(1+|B|),C(1+|B|)]$, and the complementary spectrum starts at $m-C(1+|B|)$. With $\varepsilon$ small and $R$ large these clusters are separated by $cR$, uniformly on (3). The rank is still $2^{32}$.

The growing scalar $V(B)$ shifts both clusters equally. In particular the fast Sylvester equation is exactly

$$
H_{a,Q}X-XA=F
\quad\Longleftrightarrow\quad
\widehat H_{a,Q}X-X\widehat A=F.
\tag{5}
$$

At $|B|\asymp R^{2/3}$ the scalar can be of order $R^{8/3}$, but it does not close this gap. Estimating the two unshifted spectra separately from zero would lose the relevant comparison. The contour in (5) is centered after the common subtraction; all neutral energies remain inside it.

## Weighted physical graph

Use the exact metric, density, scalar-normal identification and full coarse orbital derivative of the [second physical graph](survivor-physical-second-graph.md). Let $D_s$ comprise the independent child/center derivatives and $k=S^{-1/2}\eta$. Define the fixed weighted differential norm

$$
\mathfrak W_{6,4;R}(f)
=\sum_{\substack{W\text{ an ordered word in }D_s\\|W|\le4}}
\|\langle B\rangle^6Wf\|.
\tag{6}
$$

The weight does not replace or bound the coefficient's full orbital momentum. A growing orbital graph still pays for that growth in (6).

The proof of the preceding physical construction becomes uniform on (3) with the following coefficient ledger. Every statement is in the fixed normal moment and derivative norms required for that construction:

| Contribution | Uniform bound on (3) |
| --- | --- |
| Exact band column and a fixed derivative of order $j$ | $C_jR^{-j}$ after the standard normal scaling |
| True-normal versus affine quadratic potential on the band | $C|B|^2/R$ |
| Remaining normal Yukawa and quartic coordinate differences | At most $C\langle B\rangle^2/R$ |
| Complete metric, divergence, density and slow-column source | $C/R$ on the second slow/orbit graph |
| Complete first source coefficient $F_\alpha$ and its two required base derivatives | $C\langle B\rangle^2/R$ |
| Fast Sylvester correction coefficient $X_\alpha$ and those derivatives | $C\langle B\rangle^2/R^2$ |

For the quadratic line, the Kato angle is $O(|B|/R)$ and its same-normal block differs from the identity by $O(|B|^2/R^2)$. Comparing the center quadratic matrix, the term linear in $B$, and the quadratic-in-$B$ term therefore gives $C|B|^2|z|^2$. Normal moments supply the displayed factor $R^{-1}$. The exact inverse metric and its finitely many derivatives have uniform constants on the fixed small cone. The remaining entries follow from the same actual coefficient formulas, not from their bounded-child constants.

Equation (5) gains $R^{-1}$ without introducing derivatives of the common scalar $V(B)$. Those derivatives do enter later when the differential correction is commuted through the retained child operator. Since the correction has slow order at most two, the largest new child multiplier is

$$
\nabla_BV(B)=O(\langle B\rangle^3).
\tag{7}
$$

It multiplies a correction coefficient bounded by $C\langle B\rangle^2/R^2$, so degree five suffices for that term. Products of two first-source coefficients have degree at most four. The weight six in (6) covers these contributions, their finite adjoint/connection terms and the lower polynomial degrees. No growing derivative order is being estimated.

Consequently the existing construction gives, uniformly for coefficient support in (3),

$$
\boxed{
\|H_3\mathcal J_{2,R}f-\mathcal J_{2,R}K_{1,R}f\|
\le\frac C{R^2}\mathfrak W_{6,4;R}(f).
}
\tag{8}
$$

Here $K_{1,R}$ is the complete physical band compression, not a projection onto (1). The operator-domain reconstruction, near-isometry on its differential graph and full Clifford content are unchanged. Constants in (8) are independent of a subsequently chosen child cutoff radius below $\varepsilon R/2$.

For $f$ in the child range $P_L$, all child factors in (6) are controlled by the fixed weighted window estimate. With a bounded outer center/orbit graph, this gives a bound $C_L$ for (6), also under the exact child evolution. This is the joint graph statement needed when the support is cut off at a growing radius.

## Exponential child collar

Choose

$$
K(R)=D R^{2/3},\qquad D>0\text{ fixed}.
\tag{9}
$$

For sufficiently large $R$, $3K(R)<\varepsilon R$ and $K(R)>2C_0(1+L)$. Therefore (2) is bounded by

$$
e^{-c_D R},\qquad c_D=2^{-3/2}cD^{3/2}.
\tag{10}
$$

The rate can exceed any prescribed positive constant by choosing $D$ once. The larger $D$ changes the onset and the prefactor, not the limit $K(R)/R\to0$.

Crucially, the full physical cutoff commutator is estimated on its derivative collar. The reconstruction is differential and local in $B$; its nonlocal fast inverse acts only in the normal variable. Thus every term in $[H_3,\chi_K]\mathcal J_{2,R}f$ uses child coefficient derivatives on that collar. Applying the exact metric bounds and (6) there, rather than using a global $O(R^{-1})$ error, gives

$$
\boxed{
\|[H_3,\chi_{K(R)}]\mathcal J_{2,R}
(e^{-itH_2}P_L\otimes1)f\|
\le C_{L,D}(1+R)^p e^{-c_D R}\,\mathfrak O_4(f).
}
\tag{11}
$$

Here $p$ is a fixed finite exponent and $\mathfrak O_4$ is the spectator center/orbit graph through order four. In (11), an auxiliary child cutoff equal to one near $|B|\le2K$ and supported in $|B|<3K$ is understood before reconstruction; its derivatives lie outside the displayed commutator support. Thus the reconstruction is only used inside its genuine coordinate cone. All derivative, cutoff and fixed child-weight powers are included in the polynomial prefactor. Constants are uniform in $t$, in all child angular labels and multiplicities within the window, and under spectator entanglement.

For an externally moving radius, the time term has the same exponential tail with

$$
\frac{|\dot K|}{K}=\frac23\frac{|\dot R|}{R}
\tag{12}
$$

kept in its prefactor. Alternatively the static physical multiplier $\chi_*(B/(D r^{2/3}))$ adds center derivatives of order $r^{-1}$ and $r^{-2}$; their supports lie in the same child collar and are bounded by (11) with the corresponding center graph. Neither choice discards the moving-boundary source.

## Fast normal collar

The exact affine band can also be localized in a fixed larger normal tube at an exponential rate. This requires one finite-order improvement beyond the earlier polynomial tail statement. In the scaled normal variable $x=\sqrt m\,z$, the real-cone operator has the uniform matrix lower bound $\mathcal W(x)\ge c_0|x|^2-C$. Apply the weighted energy identity with a smooth saturation of $\phi=a|x|^2$, choosing $2a^2<c_0$. The term $|\nabla\phi|^2/2$ is then absorbed by the quadratic lower bound outside a fixed ball. The interior is controlled by the ordinary resolvent norm on the fixed contour. Hence

$$
\|e^{a|x|^2}(\mathcal H-\zeta)^{-1}f\|
\le C\|e^{a|x|^2}f\|.
\tag{13}
$$

For the low band, apply the same identity to each eigenvector and sum over its fixed rank. Finite weighted elliptic bootstrap and the differentiated contour formulas give the required finite normal and base derivatives after replacing $a$ by a smaller fixed $a'>0$. Polynomial coefficients are paid by this fixed loss of exponent. The complementary Sylvester inverse retains this Gaussian class and its $R^{-1}$ gain. Thus the finitely many columns in (8), including the correction, have the corresponding Gaussian graph bounds; no estimate uniform in derivative order is asserted.

A normal cutoff whose derivative begins at $|z|=M$ therefore has source bounded by a fixed polynomial times

$$
e^{-a'mM^2}.
\tag{14}
$$

The true physical normal chart can be taken with this fixed larger radius after increasing its radial onset: $M/R\to0$, and its exact inverse metric remains uniformly invertible. The constants and onset may depend on $M$. Choosing $M$ once makes the normal-collar rate exceed any prescribed constant as well. This does not change the internal remainder in (8).

## Window budget and remaining propagation

On the accepted odd windows, write $r_n\ge\kappa_- n$ for sufficiently large $n$, with $\kappa_->0$, and $T_n\le C\gamma_n^{-1}$, $\gamma_n\asymp e^{-\pi n}$. For prepared coefficient families whose outer graph and moving-collar prefactors grow at most polynomially in $n$, choose $D$ and $M$ so both collar rates times $\kappa_-$ exceed $\pi+1$. The bounded classical velocity supplies this condition for (12) along the prescribed survivor. Equations (11)–(14) then give a summable sequence of absolute child and normal localization budgets:

$$
\sum_n T_n\,\operatorname{poly}(r_n)
\left(e^{-c_Dr_n}+e^{-c_Mr_n}\right)<\infty.
\tag{15}
$$

The tail of this sum tends to zero. If a complete-flight budget of size $\gamma_n^{-2}$ is required, choose the rates to exceed $2\pi+1$ instead. This is permitted by the same fixed choices of larger collar constants.

Equation (15) concerns the localization source of the exact-child point-sector preparation, not the complete physical residual. The latter still has the internal estimate (8); $T_n r_n^{-2}$ is not small. Also $P_L$ reduces $H_2$, but no theorem here says that $P_L$ reduces $K_{1,R}$. Its retained interaction and differential connection can couple the coefficient to other child types, point states or continuum. Maintaining the prepared point class, or estimating that leakage, is an additional propagation problem. A projected model is not substituted for this missing statement.

Thus the high-row Agmon window supplies enough child decay to overcome the exponential clock without leaving the binary cone, and the full physical graph estimates remain controlled on that growing support. The fixed-cutoff obstruction from batch 088 has been removed on this stated sector. Quantified internal cancellation and persistent coefficient-class control remain open; the original higher-rank spectral assertion is unresolved. The new deductions await independent review.
