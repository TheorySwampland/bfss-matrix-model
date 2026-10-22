# SU(4) asymmetric product source return

Date: 2026-10-22. Batch: 078. Status: complete product form estimates at critical total weight two, strong selected continuity at every threshold, norm continuity after a fixed compact source, and a momentum-separated norm-continuous version. These realize the actual point-neck fine source in the restored \(211\) free-eighteen-dimensional model and give the precise weaker-weight return of the \(22\) complementary current. The unit [ENTRY](../ENTRY.md) was read fully for this batch.

The critical asymmetric Hilbert estimate is already proved in [SU(3) asymmetric threshold resolvent](su3-asymmetric-threshold-resolvent.md), equations (7)–(13). The new work extends that input to the complete product form, treats its selected continuity and source-conditioned norm continuity, and applies it in the literal source slots of the batch-077 notes. No old certificate or calculation is rerun. In particular, the source moment belongs to the extracted column in [low-band source second moment](su3-low-band-source-second-moment.md); no moment of a modified child atom is substituted for it.

## Product and weight

Let \(T=-c\Delta_y\), \(c>0\), on \(\mathbb R^d\), where \(d=9\) or \(18\). A fixed positive definite center mass matrix is reduced to this convention by a fixed linear coordinate change, with equivalent radial weights. Let \(A\ge0\) be any independent self-adjoint child operator, with arbitrary spectral type and multiplicity, and put

$$
K=A+T,\qquad m\ge1,\qquad
r=\langle y\rangle,\qquad
\mathcal Q_{K,m}=D((K+m)^{1/2}).
\tag{1}
$$

The complete weighted form and its dual are

$$
\begin{aligned}
\mathcal D_{-t}^{r}
&=\{u:r^{-t}u\in\mathcal Q_{K,m}\},\\
\|u\|_{\mathcal D_{-t}^{r}}^2
&=m\|r^{-t}u\|^2
+c\|\nabla_y(r^{-t}u)\|^2
+\|A^{1/2}r^{-t}u\|^2,\\
\mathcal Y_t^{r}&=(\mathcal D_{-t}^{r})^*.
\end{aligned}
\tag{2}
$$

The pivot is the original product Hilbert pairing. These are outer-weighted spaces; they retain the full child form. They are stronger output spaces than the corresponding total-negative-weight spaces when a physical total radius is available.

For nonreal \(z\), the actual resolvent has its ordinary form realization \(\mathcal Q_{K,m}^*\to\mathcal Q_{K,m}\). Since every positive-weight source space in (2) embeds into \(\mathcal Q_{K,m}^*\), all maps below agree with that resolvent. Boundary values always mean the specified incoming or outgoing limit of this operator.

## Critical asymmetric estimate

For

$$
\frac12<b<\frac32,\qquad a=2-b,
\tag{3}
$$

and every finite real-energy ceiling \(E_*\), the complete product satisfies

$$
\boxed{
\sup_{\substack{\operatorname{Re}z\le E_*\\
\pm\operatorname{Im}z\ge0}}
\|(K-z)^{-1}_{\pm}\|
_{\mathcal Y_a^{r}\to\mathcal D_{-b}^{r}}
\le C_{a,b,c,E_*,m}.
}
\tag{4}
$$

The constant is independent of \(A\) and its multiplicity. Reflection gives the actual reversed map

$$
\bigl((K-z)^{-1}_{\pm}\bigr)^*
=(K-\bar z)^{-1}_{\mp}:
\mathcal Y_b^{r}\longrightarrow\mathcal D_{-a}^{r}.
\tag{5}
$$

At a nonreal parameter the signs simply identify the half-plane; at a real parameter (5) exchanges the selected boundary values. In particular, \(a=b=1\) is the complete critical product map. For \(1/2<s<1\), the useful asymmetric pair is

$$
\boxed{
(K-z)^{-1}_{\pm}:\mathcal Y_{2-s}^{r}\to\mathcal D_{-s}^{r},
\qquad
(K-\bar z)^{-1}_{\mp}:\mathcal Y_s^{r}\to\mathcal D_{-(2-s)}^{r}.
}
\tag{6}
$$

These maps do not assert a symmetric \(\mathcal Y_s\to\mathcal D_{-s}\) inverse at free energy zero.

For clarity, the dimension extension of the existing Hilbert input is explicit. In dimension \(d\), its radial angular operator is
\(\mathcal A_d=-\Delta_{\mathbb S^{d-1}}+(d-1)(d-3)/4\). The same displayed power multiplier, with \(\mu_b=3-2b\in(0,2)\), therefore gives

$$
\bigl\||y|^{-b}(-\Delta/2-z)^{-1}|y|^{-a}\bigr\|
\le
\frac{2}{\sqrt{\alpha_d\mu_b(2-\mu_b)}},
\qquad
\alpha_d=\frac{(d-1)(d-3)}4>0.
\tag{7}
$$

This is the same all-angular calculation with its actual dimension constant; no fixed angular window is used. Scaling the kinetic coefficient and replacing homogeneous weights by \(r\) gives the inhomogeneous Hilbert estimate. Resolving the entire spectrum of \(A\) then replaces the free parameter by \(z-\lambda\), \(\lambda\ge0\), and proves
\(r^{-b}(K-z)^{-1}r^{-a}\) uniformly bounded. Every child ground and positive atom remains in this direct integral.

## Full form lift

Here is a lift that also applies to the momentum-cutoff estimate below. Write \(W_t=r^{-t}\), and let \(\kappa(T)\) be either the identity or a fixed bounded real smooth free-momentum multiplier. It commutes with \(A^{1/2}\), the free momenta, and \(K\). Suppose its weighted Hilbert resolvent is bounded at both reflected endpoint pairs \((a,b)\), \((b,a)\).

For a Hilbert source, set \(u=(K-z)^{-1}\kappa(T)W_af\). The exact weighted energy identity is

$$
q_K[W_bu]
=\operatorname{Re}z\,\|W_bu\|^2
+\operatorname{Re}\langle W_b^2u,\kappa(T)W_af\rangle
+c\|(\nabla W_b)u\|^2.
\tag{8}
$$

The source pairing is bounded by \(C\|W_bu\|\|f\|\), since \(W_a,W_b\) are bounded multipliers and \(\kappa\) is bounded. The logarithmic derivative of \(W_b\) is bounded. The Hilbert resolvent bound and \(\operatorname{Re}z\le E_*\) therefore control the complete norm in (2), including \(A^{1/2}\). Applying this result to the reflected endpoint pair and taking adjoints gives the form-dual-to-weighted-Hilbert bound.

For the remaining form output, use the graph observation

$$
\mathcal A_tu=
\left(\sqrt m\,W_tu,
\sqrt c\,W_tp_{y_j}u\ (1\le j\le d),
W_tA^{1/2}u\right).
\tag{9}
$$

Its norm is equivalent to (2), with constants independent of \(A\). A form source has the represented order

$$
F=\mathcal A_a^*f
=\sqrt m\,W_af_0
+\sum_j\sqrt c\,p_{y_j}W_af_j
+A^{1/2}W_af_A,
\qquad \|f\|\le C\|F\|_{\mathcal Y_a^r},
\tag{10}
$$

where a bounded linear representation can be chosen by the graph Riesz map. In (8), the derivative and child-form terms are paired in exactly this order. Commutation of \(\kappa(T)\) with the displayed momenta and \(A^{1/2}\) bounds the full source pairing by
\(C\|f\|(\|W_bu\|+\|u\|_{\mathcal D_{-b}^r})\). For example, the relevant momentum test is
\(W_a\kappa(T)p_{y_j}(W_b^2u)\), which equals a bounded operator on the weighted derivative in (9), plus a bounded weight-derivative term. No spectral multiplier is commuted through a spatial weight.

The already obtained weighted-Hilbert bound and one quadratic absorption in (8) give the full map \(\mathcal Y_a^r\to\mathcal D_{-b}^r\). This proves (4), with its two derivative endpoints and the spectator form. It also retains the form-source contact term rather than inferring the result from an external Hilbert sandwich alone.

## Selected continuity at the critical weight

For each fixed \(A\), the families in (4) are strongly continuous on their respective closed half-planes, locally in the real parameter, as maps with the displayed source and output spaces. At zero the two limits agree by the common free zero Green limit and the real negative-energy inverse on the child spectral fibers. This is a strong-operator statement, not operator-norm continuity at the critical total weight \(a+b=2\).

The zero limit can be made precise on a dense source class. For the free operator, let \(\chi_M\) be a fixed compact spatial cutoff. In dimensions nine and eighteen, the Newton kernel and local form regularity give

$$
R_T(0)\chi_M:\mathcal Y_a^r\longrightarrow L_a^2.
\tag{11}
$$

The far field of a compact form source is bounded by \(C_M|y|^{2-d}\) times its compact form-dual norm; its derivative has one further inverse power. The required Newton moment is finite because \(a<3/2<(d-4)/2\). The local part follows from the form inverse. In particular this zero response is an unweighted \(L^2\) vector, so the actual resolvent identity gives

$$
\boxed{
\|(R_T(z)-R_T(0))\chi_M\|
_{\mathcal Y_a^r\to\mathcal D_{-b}^r}
\le C_M|z|.
}
\tag{12}
$$

The same identity holds for either selected positive boundary after taking its admitted limit. Since \(\chi_Mf\to f\) in \(\mathcal Y_a^r\) and (4) is uniform, (12) proves strong continuity at zero for every source. At a nonzero free energy, compact smooth data with finitely many angular components have continuous selected radial Green solutions and weighted derivatives; their outgoing tails lie in the displayed spaces because \(a,b>1/2\). This dense class and the same all-angular bound give strong continuity there.

For the product, first restrict to a bounded spectral interval of \(A\) and use its direct-integral representation. The fiber source and form norms are those of the free operator with mass \(m+\lambda\). Each fiber has the just established strong continuity, including at \(\operatorname{Re}z=\lambda\), and the complete form estimate supplies an integrable uniform majorant. Dominated convergence proves the assertion on the restricted source class. Density of bounded child spectral intervals and the uniform bound (4) remove that restriction. This retains the complete child spectrum rather than excluding its threshold fibers.

Norm continuity really can fail before a source is inserted. Already for \(A=0\), conjugate
\(W_b(R_T(-R^{-2})-R_T(0))W_a\) by dilation \(y=RY\). On fixed annular test vectors its limit is the nonzero homogeneous-weight sandwich of \(R_T(-1)-R_T(0)\), up to the fixed kinetic scaling. The factor is \(R^{2-a-b}=1\). Thus its norm does not tend to zero. The analogous dilation with \(a=b=s<1\) grows as \(R^{2-2s}\) and excludes a uniform symmetric subcritical inverse.

## Fixed compact source

Let \(B:\mathcal X\to\mathcal Y_a^r\) be a fixed compact operator, in the actual source metric. Then

$$
\boxed{
R_K^{\pm}(z)B:\mathcal X\longrightarrow\mathcal D_{-b}^r
\quad\text{is compact and norm continuous on each selected side.}
}
\tag{13}
$$

Approximate \(B\) in operator norm by finite-rank maps. Strong continuity handles each finite-dimensional range uniformly on its unit sphere, and (4) controls the approximation error. This is the missing justification for passing from strong critical limits to a norm-continuous actual source response. It requires a fixed compact source; a merely bounded source with the same weight does not suffice.

The reflected statement keeps its orientation:

$$
\boxed{
B^*R_K^{\mp}(\bar z):
\mathcal Y_b^r\longrightarrow\mathcal X^*
\quad\text{is the compact norm-continuous adjoint of (13).}
}
\tag{14}
$$

Here \(B^*\) acts on \(\mathcal D_{-a}^r\), precisely the target of (5). No source weight is transferred to the opposite side by renaming an endpoint. A bounded observation \(C:\mathcal Z\to\mathcal Y_b^r\) can be inserted to give \(C^*R_K^{\pm}(z)B\). A norm-continuous compact family \(B(z)\), with these same endpoint spaces, also works by adding its norm-continuous difference before applying this argument.

## Momentum-separated estimate

There is a second estimate needed by the complete deep-fiber realization. Let \(\kappa_1\) be a real smooth bounded function of \(T\), vanishing for \(T<\nu\), where \(\nu>0\), and equal to one above a fixed larger energy. For any fixed

$$
a>\frac12,\qquad b>\frac12,
\tag{15}
$$

the same complete product obeys

$$
\boxed{
R_K^{\pm}(z)\kappa_1(T):
\mathcal Y_a^r\longrightarrow\mathcal D_{-b}^r
\quad\text{bounded and norm continuous},
\qquad \operatorname{Re}z\le E_*.
}
\tag{16}
$$

The constants are independent of the complete nonnegative child \(A\). On a fixed closed half-plane real strip, one may take every Hölder exponent
\(0<\alpha<\min\{a-1/2,b-1/2,1/2\}\). In particular this gives the \((s,s)\), \((1,s)\), and \((s,1)\) product form maps for \(1/2<s<1\), after the stated momentum cutoff.

Here is a direct Hilbert-space proof of the needed uniformity. Split the free spectral support into a compact annulus \(\nu\le T\le L\), with \(L>2(E_*+1)\), and its high-frequency complement. On the annulus, polar Fourier coordinates define the complete free restriction map \(\Gamma(t)\). If \(f\in L_a^2\), its Fourier transform is in \(H^a\). Smooth coordinates on this fixed annulus and the one-dimensional Hilbert-valued Sobolev estimate give

$$
\|\Gamma(t)W_a-\Gamma(t')W_a\|
\le C_{a,\alpha}|t-t'|^\alpha,
\qquad 0<\alpha<\min\{a-1/2,1/2\}.
\tag{17}
$$

For example, use any intermediate Sobolev exponent in \((1/2,1)\); the estimate follows by Cauchy–Schwarz against
\(|e^{i\tau t}-e^{i\tau t'}|^2(1+\tau^2)^{-a_0}\) in the one-dimensional Fourier variable. The same proof works for an arbitrary Hilbert multiplicity. Applying it to both weights makes the compactly supported operator-valued density
\((\Gamma(t)W_b)^*\kappa_1(t)\Gamma(t)W_a\) Hölder continuous. Its Cauchy integral has bounded, separately Hölder-continuous boundary values, with any slightly smaller exponent; subtracting its value at the possible pole proves this directly. These estimates are uniform under the spectral shift \(z\mapsto z-\lambda\) for all \(\lambda\ge0\).

On the high-frequency complement, \(|t+\lambda-z|\ge c(t+\lambda)\). The unweighted multiplier and its resolvent difference are bounded and Lipschitz uniformly in \(\lambda\); the two bounded weights preserve these bounds. This proves the Hilbert version of (16) after the full child spectral integral.

The form lift (8)–(10) applies with this exact \(\kappa_1(T)\). It also transfers norm continuity. Indeed, for two parameters on the same side, the difference field \(v=(R_K(z)-R_K(w))\kappa_1(T)F\) satisfies
\((K-z)v=(z-w)R_K(w)\kappa_1(T)F\). The weighted energy identity bounds its form norm by its already controlled weighted-Hilbert difference and the term
\(|z-w|\|W_bv\|\|W_bR_K(w)\kappa_1(T)F\|\). First use Hilbert sources, then reflected duality, then this identity for general represented form sources. This preserves any of the strict exponents just stated.

For a low-momentum cap \(\kappa_0=1-\kappa_1\), the critical map follows from (4) and the weighted boundedness of the smooth compact free multiplier. Its threshold continuity is the strong continuity established above. Neither cap is commuted through a physical conic cutoff. On a deep product fiber, a cap acts on every source, finite probe and point coordinate of that same fiber. The undecaying \(C_3\otimes1_y\) couplings therefore keep a common assigned weight. Splitting weights merely by the names of source rows would not be justified.

## Physical total radius

Suppose \(A\) is a physical child Hamiltonian with its local charge product rule, and let \(\varrho=\langle X,y\rangle\). For every fixed positive exponent \(t\) used above, the multiplier \((r/\varrho)^t\) is bounded on the full product form. Consequently

$$
\mathcal D_{-t}^{r}\hookrightarrow\mathcal D_{-t}^{\varrho},
\qquad
\mathcal Y_t^{\varrho}\hookrightarrow\mathcal Y_t^r.
\tag{18}
$$

Thus admitted positive-total-weight sources give the stronger outer-weight output in (4), (6), and (16), and hence the corresponding total-negative output. A child spectral projection or point extraction is bounded in the outer form because it commutes with \(r\); no positive physical moment of a modified atom is required for that outer extraction. This does not define that extraction on arbitrary total-negative fields by itself.

## Actual restored fine source

Use the literal source of [point-neck physical source](su4-point-neck-physical-source.md). Its complete pair column is
\(K=(-C_3s_\theta,\ C_fc_\theta)^{\mathsf T}\), and the source-side neck \(\nu\) stays where it was originally placed. The fine component of \(K\nu s_\theta C_P^*t\) is exactly

$$
B_s t:=C_fc_\theta\nu s_\theta C_P^*t.
\tag{19}
$$

This is the actual fine source, not an independently normalized row inverse. On the matched finite leaf \(C_f=\sqrt\gamma\), with the original finite source multiplicity and every displayed multiplier retained. Its model is

$$
\ell=E_{\mathscr E}+T_x+T_y,
\qquad (x,y)\in\mathbb R^{18}.
\tag{20}
$$

Here \(E_{\mathscr E}\) is the complete fixed finite positive-band energy matrix. The batch-077 two-moment source theorem proves, for \(1/2<s<1\),

$$
B_s:L^2_{-s}(y)\longrightarrow X_{2-s}(x,y)
\hookrightarrow\mathcal Y_{2-s}^{\ell},
\tag{21}
$$

boundedly, and proves compactness when the input is \(H^1_{-s}(y)\). The finite point-column moment controls the escaping total-radius tail; local Rellich controls the remaining outer variable. Multiplication by the original bounded source cuts and \(C_f\) preserves these facts. Only proper source rows with the specified inner neck are included. A finite probe row with no such neck receives no outer gain from this argument.

Combining (6), (13), and (21) gives the concrete restored-opening estimate

$$
\boxed{
(\ell-z)^{-1}_{\pm}B_s:
H^1_{-s}(y)\longrightarrow\mathcal D_{-s}^{\ell}
\quad\text{compact and norm continuous through every opening.}
}
\tag{22}
$$

On \(L^2_{-s}(y)\) the same response is bounded; compactness there is not asserted. The exact reflected end map is

$$
\boxed{
B_s^*(\ell-\bar z)^{-1}_{\mp}:
\mathcal Y_s^{\ell}\longrightarrow H^{-1}_s(y),
\qquad
B_s^*=C_Ps_\theta\nu^*c_\theta C_f^*.
}
\tag{23}
$$

It is compact and norm continuous by adjunction of (22). The factors in (23) are reversed in the original source metric. If a network uses dressed coordinates, its actual metric and congruence factors must remain around this map; they are not replaced by identity.

The coarse component \(-C_3s_\theta\nu s_\theta C_P^*t\), every deep source piece, and all original currents remain in the coupled principal system. Equation (22) computes the response of its literal admissible fine source. It does not replace that whole system by independent free row inverses or assign a positive source weight to identity forcing.

## Complementary singleton current

The actual source map of [two-pair principal complement](su4-two-pair-principal-complement.md), equation (18), will be denoted by \(\Psi_s(z)\). Its displayed order is
\([K_e,c]\eta Q_d\chi u\), where \(u=R_1(z)C_0\xi\) and the original fixed-core current is retained. It satisfies

$$
\Psi_s(z):X_{-s}\longrightarrow\mathcal Y_{2-s}^{K_e;\varrho}
\quad\text{boundedly},
\qquad K_e=e+H_2+T_y.
\tag{24}
$$

The frozen note states compactness only for \(1/2<t<\min\{s,2-s\}\). The following range enlargement is a new deduction and does not assume the larger range was already stated. If an operator is bounded into \(\mathcal Y_r\) and compact into one \(\mathcal Y_{t_0}\), \(t_0<r\), then it is compact into every fixed \(\mathcal Y_t\), \(t<r\). Indeed, for a compact-radius output cutoff \(\chi_L\), \(\chi_L:\mathcal Y_{t_0}\to\mathcal Y_t\) is bounded, while

$$
\|(1-\chi_L)f\|_{\mathcal Y_t}
\le C L^{t-r}\|f\|_{\mathcal Y_r},
\qquad t<r.
\tag{25}
$$

The dual-form product rule includes the cutoff derivative in this estimate. The operator is therefore a norm limit of compact truncated maps. A norm-continuous family in \(\mathcal Y_{t_0}\), locally uniformly bounded in \(\mathcal Y_r\), is likewise norm continuous in every \(\mathcal Y_t\), \(t<r\). For (24), the localized family is norm continuous because its actual inverses are massive or full-fast gapped inverses; their weighted resolvent identities keep all displayed source factors.

Taking \(r=2-s\) proves the extended compactness range

$$
\boxed{
\Psi_s(z):X_{-s}\longrightarrow\mathcal Y_t^{K_e;\varrho}
\quad\text{compact and norm continuous for every fixed }t<2-s.
}
\tag{26}
$$

In particular one may now choose \(1<t<2-s\). Equations (4), (13), and (18), with the finite energy shift \(e\) retained, give compact norm-continuous critical feedback into the full outer graph \(\mathcal D_{-1}^{K_e;r}\). The asymmetric refinement is

$$
\boxed{
\begin{aligned}
(K_e-z)^{-1}_{\pm}\Psi_s(z)&:
X_{-s}\longrightarrow\mathcal D_{-s}^{K_e;r}
&&\text{boundedly},\\
(K_e-z)^{-1}_{\pm}\Psi_s(z)&:
X_{-s}\longrightarrow\mathcal D_{-(s+\eta)}^{K_e;r}
&&\text{compactly and norm continuously},
\quad 0<\eta<1-s.
\end{aligned}}
\tag{27}
$$

For the second line choose \(t=2-s-\eta>1\) in (26). Compactness into the exact first-line endpoint is not inferred from the available bounds. The full physical \(H_2\), its ground branch, every positive atom, and its continuous spectrum remain in \(K_e\); its identity forcing is not a source of the form (24).

## Hybrid interface consequence

There is an actual bounded compact cross form between a critical product slot and an admitted regular coordinate. For the finite point-neck column (19), (21) gives \(B_s:H^1_{-s}\to\mathcal Y_1\), compactly, since \(2-s>1\). Its true adjoint therefore maps \(\mathcal D_{-1}\to H^{-1}_s\), compactly. Thus

$$
\begin{pmatrix}0&B_s\\B_s^*&0\end{pmatrix}:
\mathcal D_{-1}\oplus H^1_{-s}
\longrightarrow
\mathcal Y_1\oplus H^{-1}_s
\tag{28}
$$

is a compact cross form in the original metric. Equation (22) additionally shows that its source-conditioned critical response actually reaches the regular weight \(-s\). This conclusion uses the specified neck source and its moment, rather than a symmetric subcritical free inverse.

For the complete network the weight assignment must still follow its coupled momentum sectors. An undecaying deep operator such as \(C_3\otimes1_y\) does not become a compact cross form by calling one of its rows a probe. The low-outer-momentum part of every coupled source and point fiber keeps weight one; the whole high-momentum fiber admits (16). Physical conic cutoffs and the actual source Gram create their own retained commutators. Only genuinely gained neck maps such as (19) or (24), and their verified reflected slots, are covered by (28).

These results provide actual product boundary and source end maps at restored openings. They do not invert the complete coupled interface, delete its ground or point coordinates, or turn generic negatively weighted forcing into an admissible positive-weight source.
