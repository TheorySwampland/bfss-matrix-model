# SU(4) neck penalty commutator

Date: 2026-10-23. Batch: 084. Status: the original homogeneous coarse-neck part of the nonlocal child-penalty current gains two total spatial weights. Its physical output is compact in the positive form-dual spaces specified below. A complete literal neck-after-cap subdivision preserves this estimate through exact cancellation of the apparent one-power cap errors. The result closes this part of the global comparison residual, including the finite probe. It does not place an arbitrary child-only padding current, the kinetic incidence, or the full \(\Phi=-\Omega f\). The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original current and scope

Keep the actual complete coarse product and original whole-band source:

\[
L_c=H_3+T_y,\qquad K_c=L_c+V_3,
\qquad V_3=C_3C_3^*,\qquad C_3=(C_{\mathrm p},B_3).
\tag{1}
\]

The proper column row \(C_{\mathrm p}\) retains every physical cut, complete positive SU(2) matching eigenspace, frame copy and multiplicity. The original finite child probe \(B_3\) retains its full spectator identity. In the original direct-sum source coordinates,
\(V_3=C_{\mathrm p}C_{\mathrm p}^*+B_3B_3^*\).
This does not remove the proper–probe entries of \(C_3^*C_3\), the global fast metric, or the coupled return.

Let \(\pi_N(X_3,y)\) be the original scalar coarse-cone or comparable collar factor in the physical neck localization. Its homogeneous shape part is gauge invariant, has bounded derivatives after total-radius scaling, and is smooth on the admitted padded collar. It has its fixed total-radius core. Original fast and potential gate companions that are flat on the source kernel are retained with their actual finite-profile tails; no homogeneous Hessian bound is assigned to those gates away from that kernel.

This is a specified part of the current appearing in [global incidence residual](su4-global-incidence-residual.md), equation (14), and in the localized source of [deep-neck full retained split](su4-deep-neck-full-retained-split.md), equation (9). Merely specifying a padding \(\pi_c=1\) near an extraction support does not prove that every factor of \(\pi_c\) is of this type. A purely child-dependent padding is treated separately below.

Use total radii \(\rho=\langle X_3,y\rangle\) on the physical product and \(r=\langle x,y\rangle\) on each original proper source. Write \(\mathcal H_a\) and \(X_a\) for their weighted Hilbert spaces. All statements below concern any fixed finite interval of weight exponents; constants can depend on that interval and on the original cutoffs.

## Literal finite-leaf intertwiner

For a proper source row \(b\), let \(X_{0,b}(x)\) be its actual scalar \(2+1\) child base. Define a real source multiplier by evaluation, without changing the physical cutoff:

\[
\pi_b(x,y)=\pi_N(X_{0,b}(x),y),\qquad
\pi_{\mathrm p}=\operatorname{diag}(\pi_b)_b,
\qquad
E_{\mathrm p}=\pi_NC_{\mathrm p}-C_{\mathrm p}\pi_{\mathrm p}.
\tag{2}
\]

The original chart, Clifford and density identifications are included before evaluating the same scalar on its base. No scalar weight or physical source Gram is inverted. The new operator estimate is

\[
\boxed{
E_{\mathrm p}:X_a\longrightarrow\mathcal H_{a+2},
\qquad
E_{\mathrm p}^*:\mathcal H_a\longrightarrow X_{a+2}.
}
\tag{3}
\]

There is no source derivative in (3). The second map is the weighted adjoint of the first, on the corresponding fixed interval of exponents.

To prove the first map, use the original proper kernel in the intrinsic physical density trivialization. It has a complete finite positive child profile, the normalized inner fast profile, the original bounded physical cuts, and the source coefficient at its unchanged center \(x\). Multiplication by (2) inserts precisely
\(\pi_N(X_{0,b}(x)+B+Y,y)-\pi_b(x,y)\).
Here \(B\) is the traceless retained SU(2) tuple and \(Y\) is the genuine inner off-block normal.

At the scalar pair base the stabilizer contains \(S(U(2)\times U(1))\). There is no invariant real linear functional on either \(B\) or \(Y\). Gauge invariance of the original scalar cutoff therefore gives

\[
d\pi_N(X_{0,b}(x),y)(B+Y)=0.
\tag{4}
\]

On a fixed relative neighborhood of that base, its actual homogeneous second derivative is \(O(r^{-2})\). Taylor's formula consequently gives

\[
|\pi_N(X_{0,b}(x)+B+Y,y)-\pi_b(x,y)|
\le Cr^{-2}(|B|^2+|Y|^2).
\tag{5}
\]

This is the same physical quadratic contact proved for original cut columns in [original opening cut overlap](su3-original-opening-cut-overlap.md), equations (10)–(12), and for the parent scalar cuts in [whole-band frame extraction](su4-whole-band-frame-extraction.md), equations (18)–(19). Here it is applied to the literal commutator factor (2), rather than to a replacement source.

The complete positive matching band has all prescribed weighted Hilbert moments. The normalized fast profile satisfies \(\||Y|^2J\|\le C\langle x\rangle^{-1}\), hence in particular has a uniform second moment on the admitted child exterior. These bounds prove the \(r^{-2}\) Hilbert column estimate. Finite frame multiplicity causes no change.

For the weighted version, \(\rho/r\) and its inverse are bounded by fixed polynomial functions of the transverse displacement on the kernel. The required extra powers are paid by the same finite child and fast moments. Outside the relative neighborhood used in (5), either the positive internal variable or the fast normal is a fixed fraction of the total source radius, so the prescribed higher moments supply the same bound. The fixed total core is bounded separately. This proves (3) for the full original kernel, including its cutoff companions.

In particular an original fixed child collar inside \(C_{\mathrm p}\) is not removed. If \(x\) stays in that collar and \(|y|\) grows, the scalar neck is on its deep plateau on the bounded part of the kernel; the remaining profile tail is controlled by its moments. This differs from inserting a new child-only multiplier into \(\pi_N\) itself.

The ordinary source column and its adjoint preserve each fixed total Hilbert weight:

\[
C_{\mathrm p}:X_a\to\mathcal H_a,
\qquad C_{\mathrm p}^*:\mathcal H_a\to X_a.
\tag{6}
\]

These are the same normalized-profile and actual-cut bounds, without the Taylor difference. They apply to arbitrary physical input vectors; no point or continuous child component of such an input has been projected away.

## Both nonlocal legs

Because \(\pi_{\mathrm p}\) is self-adjoint, the complete proper penalty current has the exact formula

\[
\boxed{
[C_{\mathrm p}C_{\mathrm p}^*,\pi_N]
=C_{\mathrm p}E_{\mathrm p}^*-E_{\mathrm p}C_{\mathrm p}^*.
}
\tag{7}
\]

The source-side leading multiplier cancels algebraically. Both terms of (7) are needed: the first can have physical output outside the apparent support of the scalar neck. No support is assigned to this nonlocal output. Equations (3) and (6) prove

\[
[C_{\mathrm p}C_{\mathrm p}^*,\pi_N]:
\mathcal H_a\longrightarrow\mathcal H_{a+2}.
\tag{8}
\]

The [probe neck commutator](su4-probe-neck-penalty-commutator.md) supplies the same bound, with arbitrary larger output powers, for the original \([B_3B_3^*,\pi_N]\). It uses the actual prescribed moments of \(B_3\) and retains both nonlocal legs; it assumes no spatial moment of a modified-child atom. Thus

\[
\boxed{[V_3,\pi_N]:\mathcal H_a\longrightarrow\mathcal H_{a+2}.}
\tag{9}
\]

Every original source remains in (9). In particular this estimate is compatible with a full source Gram whose proper–probe and inter-frame entries are nonzero.

The actual physical left cut and coarse embedding, denoted in their original order by \(I_c\kappa_c\), preserve the stated positive total Hilbert weights. Therefore the contribution of this penalty current to the physical comparison source is

\[
\Phi_{N,\mathrm{pen}}=-I_c\kappa_c[V_3,\pi_N]u_c,
\qquad
\boxed{\Phi_{N,\mathrm{pen}}\in\mathcal Y_{4,a+2}
\quad\text{for }u_c\in\mathcal H_a.}
\tag{10}
\]

The sign in (10) is the sign of the \(-[K_c,\pi_c]\alpha_c\) term in the global comparison residual. Other uses of the current keep their own displayed sign. The physical source is a form-dual vector by the ordinary weighted Hilbert-to-form-dual inclusion; no differentiated-source assertion is needed.

## Positive convergence

For every strict \(t<a+2\), (10) is compact as a map

\[
\boxed{
\mathcal H_a\longrightarrow\mathcal Y_{4,t}.
}
\tag{11}
\]

Indeed its physical tail has norm \(O(R^{t-a-2})\). On a bounded physical region its output is bounded in Hilbert space; the inclusion into the physical form dual is compact by the dual of local Rellich compactness. This proof needs no derivative of the incoming field. The actual physical cut and lift stay in the left slot throughout.

The useful cases are

\[
\begin{array}{c|c|c}
\text{input}&\text{bounded physical source}&\text{compact target}\\ \hline
\mathcal H_{-1}&\mathcal Y_{4,1}&\mathcal Y_{4,t},\quad 1/2<t<1\\
\mathcal H_{-\sigma},\quad 1/2<\sigma<1
&\mathcal Y_{4,2-\sigma}&\mathcal Y_{4,t},\quad 1<t<2-\sigma\\
\mathcal H_{-1+\alpha},\quad\alpha>0
&\mathcal Y_{4,1+\alpha}&\mathcal Y_{4,t},\quad 1<t<1+\alpha.
\end{array}
\tag{12}
\]

The critical total source space embeds into the actual positive hybrid dual; the regular case supplies the strict weight greater than one used by physical radiation-free division. The source in the first line is not assigned a strict weight greater than one.

For a weakly convergent bounded input family in any displayed Hilbert space, compactness gives convergence of this actual source term in the indicated strict target norm. In particular the operator-domain local opening kernel from [selected opening kernel domain](su4-selected-opening-kernel-domain.md) can be inserted here with unweighted input, giving every compact target \(t<2\). This does not identify independent local kernel vectors with a solution of the global coupled equation.

## Literal neck after cap

There is an exact reason why the complete source matrix is needed when using the joint momentum frame. Work on an original proper output after its actual extraction and intrinsic Jacobi identification, as in [selected mismatch source matrix](su4-selected-mismatch-source-matrix.md). Keep its eight commuting real caps \(k_\epsilon\), with
\(\sum_\epsilon k_\epsilon^2=1\).
Let \(n_0,n_1\) be the original neck subdivision and its retained companion, with \(n_0^2+n_1^2=1\). Define the analysis in the literal order

\[
(\mathcal Hs)_{\epsilon\delta}=n_\delta k_\epsilon s,
\qquad
\mathcal H^*(s_{\epsilon\delta})
=\sum_{\epsilon,\delta}k_\epsilon n_\delta s_{\epsilon\delta}.
\tag{13}
\]

Thus the neck is after the cap in the observation and before it in the adjoint synthesis. The exact identity is

\[
\mathcal H^*\mathcal H
=\sum_\epsilon k_\epsilon(n_0^2+n_1^2)k_\epsilon=1.
\tag{14}
\]

Apply this blockwise to the original proper source copies, with the identity on unused source coordinates and the probe. The subdivided column \(\widetilde C=C_{\mathrm p}\mathcal H^*\) has exactly the same physical penalty. Its Gram is still
\(\mathcal H C_{\mathrm p}^*C_{\mathrm p}\mathcal H^*\),
including every cross entry. Equation (14) does not set that Gram to the identity.

For one source block let \(\pi_s\) be its multiplier from (2), and let \(\widehat\pi_s\) apply that same scalar to every subdivided copy. Define

\[
\mathcal K=\pi_s\mathcal H^*-\mathcal H^*\widehat\pi_s,
\qquad
\widetilde E=\pi_N\widetilde C-\widetilde C\widehat\pi_s
=E\mathcal H^*+C\mathcal K.
\tag{15}
\]

Here \(C,E\) denote the literal original column and its error on that block. Since the source neck is a scalar multiplier, the components of \(\mathcal K\) are \([\pi_s,k_\epsilon]n_\delta\). An individual component generally gains only one power. It must not be assigned the two-power estimate (3).

Nevertheless (14) gives exactly

\[
\mathcal H^*\mathcal K^*-\mathcal K\mathcal H=0.
\tag{16}
\]

Expanding the complete commutator, with every term retained, now yields

\[
\boxed{
\widetilde C\widetilde E^*-\widetilde E\widetilde C^*
=CE^*-EC^*.
}
\tag{17}
\]

Thus all first-order cap pieces cancel in the full penalty current. This is an exact source identity before a boundary resolvent is used, so it preserves the original selected interpretation and its full point and continuous branches.

If only the neck row \(n_0\) is kept, its analysis instead satisfies
\(\mathcal H_0^*\mathcal H_0=\sum_\epsilon k_\epsilon n_0^2k_\epsilon\).
The extra term is then

\[
C\,[\mathcal H_0^*\mathcal H_0,\pi_s]C^*.
\tag{18}
\]

It is not zero, and no two-power bound for it follows from (3). The companion neck source and its return cross entries therefore remain essential. Equations (13)–(18) do not commute a joint cap through a general full-child vector or through the finite probe.

## Fixed child padding and global remainder

For an actual product padding \(\pi_c=p(X_3)\pi_N\), the current has the exact decomposition

\[
\boxed{
[V_3,\pi_c]=[V_3,p]\pi_N+p[V_3,\pi_N].
}
\tag{19}
\]

The second term has the proved neck placement, with its original left multiplier. The first remains explicit. A fixed child annulus can persist while \(|y|\to\infty\); child moments alone cannot make that operator gain an outer weight. It is part of the complete child localization or its exact persistent comparison, unless a separately proved propagated placement is applied. For a padding not presented as a product, the same distinction is made by its literal decomposition into the original neck term and its remaining cutoff companions.

Accordingly, in the global residual

\[
e_c=r_0-\pi_c\mathbf g_c-\pi_c\mathbf r_c
+\pi_c(\mathbf E\alpha)_c-[K_c,\pi_c]\alpha_c,
\tag{20}
\]

the homogeneous-neck contribution of \(-[V_3,\pi_c]\alpha_c\) now has the positive placement (9)–(12), with exact cap bookkeeping (13)–(18). This does not prove the same placement for the kinetic current \(-[L_c,\pi_c]\alpha_c\), the child-only companion in (19), or the remaining terms of (20). No selection condition for the old/global field difference follows from this commutator estimate.

The corresponding term of \(\Phi=-\Omega f\) has actual positive-dual convergence whenever its admitted input family converges weakly in the displayed bounded graph. Whole-source optical zero must still be proved for the combined \(\Phi\); no separate zero absorption is assigned to (10). The global kinetic incidence, unpenalized fine ground and continuum, all original point branches, both residual legs and the full source metric remain in the global problem.
