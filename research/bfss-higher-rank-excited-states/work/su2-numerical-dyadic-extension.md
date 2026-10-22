# SU(2) numerical dyadic extension

Date: 2026-10-22. Batch: 074. Status: a numerical assembly of the actual rank-two active correction across all active scales. It evaluates the dyadic commutator, overlap, state correction, and degree-four weighted extension source. The [ENTRY](../ENTRY.md) was read fully. All complete macro momenta and physical child degrees of freedom remain present.

The local input is the [numerical charge lift](su2-numerical-local-charge-lift.md), with the [whole-macro construction](su2-macro-derivative-charge-lift.md). The latter preserves the former's constants and adds the macro derivative estimate for arbitrary fine graph inputs. No old certificate is recomputed here.

## Explicit partition

Write \(r=|x|\), let \(M\ge0\), and put

$$
L_0=\max\{32768,32M\},\qquad
L_j=2^{j/2}L_0,\qquad
r_j=2\sqrt2L_j,\qquad
a=\tfrac12\log2,\qquad j\in\mathbb Z.
\tag{1}
$$

On \(r_j\le r\le r_{j+1}\), set \(t=\log(r/r_j)/a\), and define the only two nonzero partition functions there by

$$
\beta_j(r)=\cos\!\left(\frac\pi2\theta(1+t)\right),\qquad
\beta_{j+1}(r)=\sin\!\left(\frac\pi2\theta(1+t)\right).
\tag{2}
$$

The fixed smooth switch \(\theta\) is zero below one, one above two, and satisfies \(|\theta'|\le5\). Its endpoint flatness makes this a smooth partition. Its exact support, overlap, and derivative bounds are

$$
\sum_j\beta_j^2=1,\qquad
\operatorname{supp}\beta_j\subset[2L_j,4L_j],\qquad
\#\{j:\beta_j(r)\ne0\}\le2,\qquad
\sum_j|\beta_j'(r)|^2
\le\frac{25\pi^2}{(\log2)^2r^2}<\frac{576}{r^2}.
\tag{3}
$$

The bound uses \(\log2>2/3\) and \(\pi<22/7\). The same overlap bound holds for the derivative supports. Since the physical principal radius has \(|\nabla r|=1\), its charge commutator obeys

$$
\|[S_o,\beta_j]\|
\le\frac{\|\beta_j'\|_\infty}{\sqrt2}
\le\frac9{L_j}.
\tag{4}
$$

Take a fine coefficient \(v\) supported in

$$
r\ge R\ge4L_0,\qquad |y|\le A r,\qquad A\ge\tfrac14,
\qquad c:=4A\ge1.
\tag{5}
$$

Then every active \(L_j\) is at least \(L_0\), and \(\beta_jv\) is supported in the input box \(2L_j\le r\le4L_j,\ |y|\le cL_j\) of the numerical local lift. In particular no map below is used below its proven onset.

Let
\(\|v\|_{\mathcal V_f}^2=\|v\|^2+\frac12\|\nabla_xv\|^2+\frac12\|\nabla_yv\|^2\).
The fine IMS identity and (3) give

$$
\begin{aligned}
\sum_j\|\beta_jv\|_{\mathcal V_f}^2
&=\|v\|_{\mathcal V_f}^2
+\frac12\int\sum_j|\beta_j'|^2|v|^2
\le2\|v\|_{\mathcal V_f}^2,\\
\sum_jL_j^{-k}\|\beta_jv\|_{\mathcal V_f}^2
&\le2(4/R)^k\|v\|_{\mathcal V_f}^2,\qquad k\ge0.
\end{aligned}
\tag{6}
$$

Only the active scale is partitioned. There is no second partition in \(y\), even when \(|y|\ll r\).

## Exact assembled equation

For each \(j\), use the local whole-macro correction \(Z_j=Z^\infty_{q,L_j}\), with the common parameter \(c\) from (5). Its final compact cutoff has support
\(3L_j/2<r<9L_j/2,\ |y|<(c+1/2)L_j,\ |Z|<15/16\).
Define

$$
\mathcal Z_qv=\sum_j\beta_jZ_j(\beta_jv),\qquad
\mathcal L_q=J+\mathcal Z_q,\qquad
\mathcal D_q=(S_o-q)\mathcal L_q-J(S_f-q).
\tag{7}
$$

The fine and coarse representatives of \(\beta_j\) are the identical principal-radius function on the whole support of the embedding and correction. If
\(\mathcal D_j=(S_o-q)(J+Z_j)-J(S_f-q)\), the exact product rule gives

$$
\mathcal D_qv
=\sum_j\left[
\beta_j\mathcal D_j(\beta_jv)
+[S_o,\beta_j]Z_j(\beta_jv)\right].
\tag{8}
$$

Both principal sums vanish separately:
\(\sum_jJ\beta_j[S_f,\beta_j]=0\) and
\(\sum_j[S_o,\beta_j]J\beta_j=0\).
This is the squared-partition identity, before taking any norm. It does not require an approximate intertwining of the radial symbols.

The local source constant \(5\cdot10^7\), the correction constant \(411\), and (4) give, for each bracketed summand of (8),

$$
\|\text{summand}_j\|
\le(5\cdot10^7+9\cdot411)L_j^{-5/2}
\|\beta_jv\|_{\mathcal V_f}
<5.1\cdot10^7L_j^{-5/2}\|\beta_jv\|_{\mathcal V_f}.
\tag{9}
$$

Every summand has \(2L_j\le r\le4L_j\) and
\(\langle y\rangle\le(c+1)L_j\).
Overlap two, followed by (6), therefore gives the numerical degree-four source bound

$$
\boxed{
\|\langle y\rangle^2\mathcal D_qv\|^2
\le\frac{4.2\cdot10^{16}(c+1)^4}{R}
\|v\|_{\mathcal V_f}^2.
}
\tag{10}
$$

The coefficient before rounding is
\(16(5.1\cdot10^7)^2=4.1616\cdot10^{16}\).
There is no overlap factor left to be selected in (10).

## State correction

The same overlap count gives numerical global norms:

$$
\boxed{
\begin{aligned}
\|\mathcal Z_qv\|&\le6576R^{-3/2}\|v\|_{\mathcal V_f},\\
\|p_y\mathcal Z_qv\|&\le9600R^{-3/2}\|v\|_{\mathcal V_f},\\
\|\mathcal Z_qv\|_{\mathcal V_o}&\le4008R^{-1}\|v\|_{\mathcal V_f},\\
J^*\mathcal Z_q&=0,\qquad J^*\mathcal L_q=1.
\end{aligned}}
\tag{11}
$$

Here the first two constants are \(16\cdot411\) and \(16\cdot600\). For the graph estimate,
\(\|\beta_jZ_j(\beta_jv)\|_{\mathcal V_o}\le501L_j^{-1}\|\beta_jv\|_{\mathcal V_f}\);
the extra term is at most \(9\cdot411L_j^{-5/2}\), and \(L_j\ge32768\). Equation (6) then gives \(8\cdot501=4008\). In particular the series converges in the actual coarse graph, not merely in the Hilbert norm. The orthogonality is exact because the radial multipliers commute with the actual fiber projection.

For the degree-four coarse plateau, put
\(q_0(y)=c_0|y|\), where \(c_0^2=1+2H(0)\) is the explicit profile constant from the [quintic floor](quintic-normal-floor-margin.md). Its value satisfies \(1\le c_0^4\le2\). Let \(U_N=\Psi_N(q_0)\) be the bounded degree-four potential. The macro-derivative note gives the actual coefficient bounds

$$
\|\operatorname{Hess}U_N(y)\|\le6|y|^2,\qquad
|\Delta_y^2U_N(y)|\le588.
\tag{12}
$$

The complete child Hamiltonian commutes with this macro current. With
\[
\mathfrak C_N[z]
=\int\langle\nabla_yz,\operatorname{Hess}U_N\nabla_yz\rangle
-\frac14\int\Delta_y^2U_N|z|^2,
\]
one obtains directly, including overlap,

$$
\boxed{
|\mathfrak C_N[\mathcal Z_qv]|
\le\frac{3.5\cdot10^7(c+1)^2}{R}
\|v\|_{\mathcal V_f}^2.
}
\tag{13}
$$

Indeed the weighted derivative square is at most
\(5.76\cdot10^6(c+1)^2R^{-1}\|v\|_{\mathcal V_f}^2\).
Multiplication by six accounts for the Hessian term. The remaining mass cost is
\(147\cdot6576^2R^{-3}\|v\|_{\mathcal V_f}^2\), which fits inside the stated rounding for \(R\ge131072\). This estimate uses the improved macro derivative in (11), rather than replacing it by the larger complete graph norm.

## Explicit rank-three plateau choice

The batch-071 floor is exactly constant for its ratio at most
\(\eta=10^{-11}e^{-8}\). One concrete radial refinement switch, inside that plateau, is

$$
t_{\mathrm{ref}}(x,y)
=\theta\!\left(\frac{4|x|}{\eta\langle y\rangle}\right).
\tag{14}
$$

It is zero for \(|x|/\langle y\rangle\le\eta/4\) and one for that ratio at least \(\eta/2\). On its transition, \(r\ge R\ge1\) implies \(|y|\ge1\), and hence \(|x|/|y|\le\eta/\sqrt2<\eta\). Thus this transition lies in the literal protected plateau. The switch is chosen on the common slow coordinates and extended constantly over the compact fast support, as required by the exact hybrid equation.

Every input \(v=t_{\mathrm{ref}}f\) lies in (5) with the explicit choices

$$
A=\frac4\eta,\qquad c=\frac{16}\eta,\qquad c+1<5\cdot10^{15}.
\tag{15}
$$

The last inequality follows from \(e^8<3000\). Moreover the switch has
\(|\nabla_{x,y}t_{\mathrm{ref}}|\le12/r\) on its transition. Thus, for a coefficient \(f\) already supported in \(r\ge R\),
\(\|t_{\mathrm{ref}}f\|_{\mathcal V_f}^2\le3\|f\|_{\mathcal V_f}^2\).
The retained ordinary radial source created by this switch still belongs to the shared coarse/fine radial matching; (14) does not erase it.

Substituting (15) into the preceding complete dyadic estimates gives

$$
\begin{aligned}
\|\langle y\rangle^2\mathcal D_qv\|^2
&\le3\cdot10^{79}R^{-1}\|v\|_{\mathcal V_f}^2,\\
|\mathfrak C_N[\mathcal Z_qv]|
&\le9\cdot10^{38}R^{-1}\|v\|_{\mathcal V_f}^2.
\end{aligned}
\tag{16}
$$

These large constants are fixed numerical values for the actual selected plateau width, not an unspecified ratio-dependent loss.

The complete-product current dual norm is \(D=2\cdot10^9\), from the [degree-four dual bound](degree-four-complete-product-dual-bound.md). For a fixed charge component \(q^2=E\le M\), the matched source pair is \((2qF,F)\), as retained in [the radial source budget](physical-radial-cutoff-source-budget.md). Thus the extension-defect contribution satisfies

$$
|\mathfrak R_{\mathrm{ext}}|
\le\varepsilon\mathcal E_{\mathrm{sum}}
+\frac{1.2\cdot10^{98}(4M+1)}{\varepsilon R}
\|v\|_{\mathcal V_f}^2.
\tag{17}
$$

If \(v=t_{\mathrm{ref}}f\), the rightmost coefficient can be replaced by
\(4\cdot10^{98}(4M+1)/(\varepsilon R)\) multiplying \(\|f\|_{\mathcal V_f}^2\).
The simultaneous state-current cost is at most
\(3\cdot10^{39}R^{-1}\|f\|_{\mathcal V_f}^2\).

There are exactly three labeled binary incidences \(12|3\), \(13|2\), \(23|1\) into the rank-three all-singleton row. Applying (17) to their separate inputs and summing gives the same displayed coefficient multiplying their summed fine graph norms. No rank-three refinement chain contains two nontrivial active children, and no extra product-lift multiplicity occurs. This statement counts the three incidence types; it does not bound the derivative norms of their physical angular cutoffs.

## Physical onset and remaining input

One elementary radius comparison is now explicit. In a valid all-singleton normal chart with total fast width \(|Y|\le1\), the physical radius satisfies
\(\rho^2=1+|x|^2+|y|^2+|Y|^2\).
On the support of (14), \(|y|\le4|x|/\eta\), and therefore

$$
\rho\ge2,\quad t_{\mathrm{ref}}\ne0
\quad\Longrightarrow\quad
|x|\ge\frac{\eta}{10}\rho.
\qquad
\rho\ge R_{\mathrm{phys}}\ge\frac{10R}{\eta},\quad R\ge4L_0
\ \Longrightarrow\ |x|\ge R.
\tag{18}
$$

This is the active-scale onset imposed by the selected plateau and numerical SU(2) lift. It is not an assertion that every physical chart is valid already at that radius.

The dyadic residual and state budgets are complete in the literal fine graph norm. The remaining physical tasks are the numerical extraction of that graph from the actual SU(3) eigenvector, the actual coarse/direct-fine matching and outer bulk coefficients, the normalized physical angular-cutoff derivatives, and the exceptional-collar weighted eigenvector estimate. Those inputs are needed to replace the graph norms in (17) by the physical orbit mass and thereby evaluate the full \(A_M\), \(B_M\), and exterior onset of the capture inequality. The [new binary geometry](su3-explicit-binary-normal-geometry.md) evaluates part of that physical geometry separately. No complete numerical capture radius or parent count follows from this note alone.
