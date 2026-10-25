# SU(4) continuous current row obstruction

Date: 2026-10-25. Batch: 106. Status: the two raw product-row bounds \(a\in\mathcal V_{-1}^{\rm out}\) and \((K-z)a\in\mathcal Y_0\) do not imply a uniform regular selected response of the bounded-energy, purely continuous \(CC\) current. The counterfamily uses the actual two physical SU(2) children, their complete fast dressing, the proper physical interior cut and the literal source caps. It does not construct one global \(H_4\) field satisfying the original extraction, incidence, coefficient and residual conditions. Thus it identifies an insufficiency of the two row norms, not a failure of the full global problem. The unit [entry](../ENTRY.md) was read fully; current status and next step 5 were consulted.

The construction uses accepted local estimates from [Schur resolvent map](su2-schur-resolvent-map.md), the exact dressing and weighted defect of [spectator uniform child dressing](su4-spectator-uniform-child-dressing.md), and the actual low spectral-width estimate of [shrinking child band gain](su4-shrinking-child-band-gain.md). It uses no identification of physical child position with a scattering position.

## Raw row and literal source

Keep the genuine product and its full physical form:

\[
K=h_1+h_2+T_Y,\qquad h_i=D_i^2,\qquad
T_Y=-\tfrac12\Delta_Y,\quad Y\in\mathbb R^9,
\qquad \mathcal A=(1,D_1,D_2,p_Y).
\tag{1}
\]

All child gauge and Clifford spaces and the center module are the original ones. Put \(m=\langle Y\rangle\), and use the outer form \(\mathcal V_s^{\rm out}\) and its physical-pivot dual \(\mathcal Y_s^{\rm out}=(\mathcal V_{-s}^{\rm out})^*\). Choose

\[
\tfrac12<\alpha_i<1,\qquad
\theta_i(X_i,Y)=\chi_i\left(\frac{|X_i|}{c_i m^{\alpha_i}}\right),
\qquad \Theta=\theta_1\theta_2,\qquad \mathcal J=[K,\Theta].
\tag{2}
\]

These are proper cutoffs in the complete physical child radius. The complete current includes both child Hamiltonian terms, the outer first derivatives, and every outer second and mixed zeroth-order term.

Fix \(E>0\) in the parent window and \(M>E\). For each child let
\[
G_i=\mathbf1_{\{0\}}(h_i),\quad
P_{i,M}=\mathbf1_{(0,M]}^{\rm pp}(h_i),\quad
E_{i,{\rm c},M}=\mathbf1_{[0,M]}(h_i)(1-G_i-P_{i,M}).
\]
Keep the original annular low and complementary caps, with \(\nu_i>\alpha_i\):
\[
Q_{i,S}=\chi(h_i/(\varepsilon_{i,0}S^{-2\nu_i}))(1-G_i),
\qquad C_{i,S}=(1-G_i)(1-\chi(h_i/(\varepsilon_{i,0}S^{-2\nu_i}))).
\]
Their fixed envelopes lie below the positive point gap and below \(M\), as in the original construction. With the original partition \(\sum_S\pi_S(Y)=1\), define the actual source operator

\[
\mathcal B_{CC}F
=\sum_SC_{1,S}E_{1,{\rm c},M}
C_{2,S}E_{2,{\rm c},M}\pi_SF.
\tag{3}
\]

Both spectral factors in (3) act after the full physical current when \(F=\mathcal Ja\). Their nonlocal child output is not assigned the current's spatial support. The operator is uniformly bounded on \(\mathcal Y_0\): the annular spectral multipliers commute with the child charges, have bounded norms, and their summed outer first derivative is bounded. This is the full form-dual statement, including the partition derivative.

## Child dressing at zero

Specialize the accepted dressing to each child alone at zero spectral parameter, and denote it by \(d_i\). It is a child-only operator and therefore commutes exactly with every outer multiplier and derivative. Let \(T_i=\mathcal J_i\chi_{i,0}\) be its unchanged scalar section with the original inner cutoff. The exact identity has the original right section:

\[
h_id_i=T_iT_{b_i}+F_i,
\qquad T_{b_i}=-\tfrac12\Delta_{b_i}.
\tag{4}
\]

For smooth profiles supported in a slow annulus \(|b_i|\asymp L_i\), the accepted weighted fast reconstruction and five-half defect give

\[
\begin{aligned}
\|(d_i-T_i)f\|_{D((1+h_i)^{1/2})}
&\le C L_i^{-1}\|f\|_{H^1},\\
\|F_if\|_{D((1+h_i)^{1/2})^*}
&\le C L_i^{-5/2}\|f\|_{H^1}.
\end{aligned}
\tag{5}
\]

The fixed inner-collar term is included: applying the weighted complementary inverse with any fixed negative input weight bounds its observation on that collar by any fixed inverse power of \(L_i\). The local fixed-core terms vanish on these inputs. Thus (5) does not presume that the nonlocal correction remains supported on the input annulus.

The section charge estimate also gives \(\|D_iT_if_{L_i}\|=O(L_i^{-1})\) for a fixed smooth profile scaled to that annulus. Combining (4)–(5) with \(T_{b_i}f_{L_i}=O(L_i^{-2})\) gives a complete child form-dual residual of order \(L_i^{-2}\).

We apply \(d_1\otimes d_2\) only to fixed smooth profiles with both slow variables in compact annuli, and with Schwartz outer profiles. Such profiles lie in the mixed Sobolev tensor domain, so successive application of the two independent child maps is legitimate. All needed mixed derivatives of the fixed profiles are bounded. The estimates below are statements on this explicit family; no unrestricted tensor map from a single ordinary first Sobolev space is being asserted.

## Scaling and complete forcing

Let \(R\to\infty\) through dyadic values and set
\[
L_i=R^{\alpha_i},\qquad z_R=E+i/R,\qquad
|p|^2/2=E.
\]
For a profile \(q(x_1,x_2,y)\), write its normalized dilation and outer modulation as
\[
U_Rq
=L_1^{-9/2}L_2^{-9/2}R^{-9/2}
e^{ip\cdot Y}
q(b_1/L_1,b_2/L_2,Y/R).
\]
Choose nonzero smooth annular child profiles and a smooth compact outer profile,
\[
q=\phi_1(x_1)\phi_2(x_2)g(y),
\qquad \operatorname{supp}g\subset\{p\cdot y>c>0\}.
\]
The child profiles take values in the allowed finite section modules and obey the actual Weyl identification; a pair of disjoint reflected angular patches supplies such profiles. Define

\[
a_R=R(d_1\otimes d_2)U_Rq,
\qquad S_R=(K-z_R)a_R.
\tag{6}
\]

The child-only dressing preserves the outer support of this family. Its weighted form estimates give
\[
\|a_R\|_{\mathcal V_{-1}^{\rm out}}\le C.
\]
For the forcing, the outer modulation contributes
\(p\cdot D_y-i+R^{-1}T_y\), while the two child kinetic terms contribute \(R L_i^{-2}T_{x_i}\). Identity (4), with its right \(T_i\) retained, and (5) therefore give

\[
\boxed{
\|a_R\|_{\mathcal V_{-1}^{\rm out}}
+\|(K-z_R)a_R\|_{\mathcal Y_0}\le C,
}
\tag{7}
\]

because \(R/L_i^2\to0\) and \(R/L_i^{5/2}\to0\). All forcing in (7) is the actual full product residual; no summand of it has been omitted or declared to satisfy a homogeneous equation.

Its source placement is only weight zero. More precisely, let \(q_0=(p\cdot D_y-i)q\ne0\). The same calculation gives \(S_R=(T_1\otimes T_2)U_Rq_0+o(1)\) in \(\mathcal Y_0\). Test this identity against \((T_1\otimes T_2)U_Rq_0\), whose full form norm is bounded and whose \(\mathcal V_{-\sigma}^{\rm out}\) norm is \(O(R^{-\sigma})\). Its pairing tends to \(\|q_0\|^2>0\). Since the entire source has outer support \(m\asymp R\), the reverse weighted bound follows from the form product rule. Thus
\[
\|S_R\|_{\mathcal Y_\sigma^{\rm out}}\asymp R^\sigma
\qquad\text{for every fixed }\sigma>0.
\]
In particular the unscaled family has no bounded positive outer source norm.

## Leading physical current

On the scalar section, the physical child radius divided by \(L_i\) tends to a fixed multiple of \(|x_i|\). The transverse fast width is \(O(L_i^{-1/2})\), whereas the slow radius is \(L_i\). Include the fixed multiple in \(c_i\), and put
\[
\Theta_0(x_1,x_2,y)
=\prod_{i=1}^2\chi_i\left(\frac{|x_i|}{c_i|y|^{\alpha_i}}\right).
\]
Choose the annuli and \(g\) so that

\[
j_0=-i\,p\cdot\nabla_y\Theta_0\,q\ne0.
\tag{8}
\]

This is possible on an actual cutoff transition with \(p\cdot y>0\). The current is caused by the dependence of the physical interior radius on the outer coordinate, even though the child carrier momentum is zero.

The proper physical radial commutator has the full twenty-seven-dimensional formula
\[
[h_i,\theta_i]
=-(\partial_{r_i}\theta_i)\partial_{r_i}
-\tfrac12\left(\partial_{r_i}^2\theta_i+
\frac{26}{r_i}\partial_{r_i}\theta_i\right).
\]
For a scaled annular section profile, its radial derivative has norm \(O(L_i^{-1})\). This follows directly from the section's radial Euler formula: differentiating the normalized fast factor produces its fixed dilation operator, with bounded profile norm, divided by the slow radius; the exact density derivatives have the same bound. This is the section calculation used in [proper radial cutoff](su2-ground-radial-cutoff.md), equations (RC7)–(RC10), and is not an ordinary-gradient estimate on an arbitrary physical field. Thus the child-current contribution on amplitude \(R\) is \(O(R/L_i^2)=o(1)\).

The correction \((d_1\otimes d_2-T_1\otimes T_2)U_Rq\) has full form norm \(O(L_1^{-1}+L_2^{-1})\). The charge-form current has derivative coefficient at most \(C/L_{\min}\) on this outer support. Its contribution on amplitude \(R\) is therefore \(O(R/L_{\min}^2)=o(1)\), without assigning child support to the correction. The outer second derivatives, including the mixed product term, contribute \(O(R^{-1})\). Finally the outer first derivative on the modulated section converges to (8). Consequently the complete current satisfies

\[
\boxed{
\mathcal Ja_R=(T_1\otimes T_2)U_Rj_0+o(1)
\quad\text{in }\mathcal Y_0.
}
\tag{9}
\]

All estimates use the full physical cut. Its scalar radial limit is used only to identify the nonzero leading coefficient, not to replace the physical Hamiltonian.

## Actual response lower bound

Solve the fixed transport equation
\[
(p\cdot D_y-i)b_0=j_0.
\]
The inverse has norm at most one. Its exponentially weighted translation formula shows that \(b_0\) is smooth, Schwartz in \(y\), retains the compact child-annular support, and is nonzero. Choose a compact outer observation \(\psi(y)\), supported away from zero, with \(\psi b_0\ne0\). Define the actual physical approximate response
\[
b_R=R(d_1\otimes d_2)U_Rb_0.
\]
The same full residual calculation as in (7) gives
\[
(K-z_R)b_R=(d_1\otimes d_2)U_Rj_0+o(1)
=(T_1\otimes T_2)U_Rj_0+o(1)
\quad\text{in }\mathcal Y_0.
\]
The replacement in the second equality uses (5); it does not change the right \(T_i\) in (4). Combining this with (9) and the elementary full-form bound
\[
\|(K-z_R)^{-1}\|_{\mathcal Y_0\to\mathcal V_0}
\le C_E R
\]
proves

\[
(K-z_R)^{-1}\mathcal Ja_R=b_R+o(R)
\quad\text{in }\mathcal V_0.
\tag{10}
\]

The section is normalized and its original cutoff is one on these inputs. Equation (5) therefore gives
\[
\|\psi(Y/R)b_R\|=R\bigl(\|\psi b_0\|+o(1)\bigr).
\]
On this observation \(m\asymp R\). Its Hilbert component alone yields, for every fixed \(t<1\),

\[
\boxed{
\|(K-z_R)^{-1}\mathcal Ja_R\|_{\mathcal V_{-t}^{\rm out}}
\ge cR^{1-t}.
}
\tag{11}
\]

No scalar resolvent has been substituted for the physical return in (10)–(11); the approximation error is passed through the actual full product inverse at its actual height.

## Bounded continuous source cap survives

Let \(w_R=(T_1\otimes T_2)U_Rj_0\), the supported leading source in (9). It has bounded Hilbert norm and
\[
\|D_iw_R\|=O(L_i^{-1}).
\]
Thus its fixed high-child projection has norm \(O(L_i^{-1})\) by the spectral theorem. Its finite ground and positive-point projections tend to zero because its physical child support escapes to an annulus of radius \(L_i\); the actual ground and finite point spaces have the required tail bounds. No infinite point-weight estimate is used.

Only annuli \(S\asymp R\) meet the outer support of \(w_R\). The actual reflected low spectral-width estimate gives
\[
\|Q_{i,S}w_R\|
\le C\bigl(L_i\sqrt{\varepsilon_{i,0}S^{-2\nu_i}}\bigr)^{2-\delta_i}
=o(1),\qquad 0<\delta_i<\tfrac12,
\]
since \(\nu_i>\alpha_i\). It is applied to the leading source's physical child support before the nonlocal projection. Hence
\[
\mathcal B_{CC}w_R-w_R=o(1)\quad\text{in }L^2.
\]
The uniform \(\mathcal Y_0\) bound for (3) absorbs the remainder of (9), giving the exact source comparison

\[
\mathcal B_{CC}\mathcal Ja_R-\mathcal Ja_R=o(1)
\quad\text{in }\mathcal Y_0.
\tag{12}
\]

Apply the same actual form inverse and observation used in (10). The lower bound survives in the genuinely bounded-energy, purely continuous remaining source:

\[
\boxed{
\|(K-z_R)^{-1}\mathcal B_{CC}\mathcal Ja_R\|
_{\mathcal V_{-t}^{\rm out}}
\ge cR^{1-t},\qquad \tfrac12<t<1.
}
\tag{13}
\]

The source has exactly the cap order (3). Both children are continuous and below \(M\); their ultralow shrinking bands have been removed. No ground existence is needed. The lower selected side has the same construction with the opposite imaginary sign and its corresponding transport inverse.

## Consequence and retained global condition

Equations (7) and (13) exclude a bound of the form
\[
\|R_K^\pm(z)\mathcal B_{CC}\mathcal Ja\|_{\mathcal V_{-t}^{\rm out}}
\le C\left(\|a\|_{\mathcal V_{-1}^{\rm out}}
+\|(K-z)a\|_{\mathcal Y_0}\right)
\]
uniformly as the selected height tends to zero, for the stated \(\alpha_i>1/2\), \(\nu_i>\alpha_i\), and \(t<1\). Rescaling the constructed fields by \(R^{-(1-t)}\) even makes both raw row norms tend strongly to zero while the displayed response stays bounded below. The obstruction is therefore not repaired by requiring strong convergence solely in these two norms.

This is a counterfamily for the actual physical product row. It has not been realized as \(a=J_{22}^*\zeta_{22}u\) for one global \(u\) obeying
\[
(H_4-z)u=Ar_a+I_{\rm phys}r_s,
\qquad r_a=M_d^{-1}(\xi-j^\sharp f),
\qquad r_s=\mathcal S_Af-jM_d^{-1}\xi,
\]
with the original global norm, independent old coordinate, proper/probe columns, incidence relation and source/Gram metric. None of those additional constraints is imposed by (7). They remain a possible source of the missing cancellation or stronger domain.

The child dressing has nonlocal child tails, so the constructed \(a_R\) is not asserted to have the literal upper-cone support of a global coarse extraction. The proved domain here is precisely the raw physical product graph in (7).

Both opposite interior/exterior currents remain in the complete equation and cancel with their original signs before estimates when the original assembly requires that cancellation. The counterfamily concerns an attempted bound on the isolated capped response from the two raw row norms; it does not discard the opposite current or prove that the globally assembled observation diverges. A successful join must use more information than those two norms, or estimate the complete correlated source rather than this separately returned current.
