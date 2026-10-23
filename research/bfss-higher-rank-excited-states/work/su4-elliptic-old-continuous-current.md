# SU(4) elliptic old continuous current

Date: 2026-10-23. Batch: 090. Status: a compact outer-momentum band above the total energy gives the actual regular old field a positive comparable-neck current, compact into source weight one. The complete child inverse and the original continuous-complement projection remain in their actual order. The proof uses the inner gain of the original normalized source and the negative source graph already supplied by its full pencil constraint. It does not treat the on-shell child sector or infer positive placement of the old residual. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original regular response

Keep the full operators and source of [complete child Schur lift](su4-complete-child-schur-lift.md):

$$
L=H_3+T_y,\qquad K=h_3+T_y,\qquad
h_3=H_3+C_3C_3^*,\qquad C_3=(\sqrt\gamma I_3,B_3).
\tag{1}
$$

The actual old regular field is

$$
u_0(z)=G_K(z)r_0(z),\qquad
r_0(z)=B_3c-\sqrt\gamma F_{3,y}(z)f_{\rm o}.
\tag{2}
$$

In particular \(u_0\) is not the massive completion \(U_{\rm o}=u_0+\sqrt\gamma P_{3,y}f_{\rm o}\). The distinction matters: a leading proper-channel wave can cancel between those two completed terms.

The full old source constraint is

$$
r_{\rm o}=\beta_{\rm o}-C_3^*U_{\rm o},\qquad
\beta_{\rm o}=A_{3,y}(z)(f_{\rm o},c),\qquad
(L-z)U_{\rm o}=C_3r_{\rm o}.
\tag{3}
$$

The [old source graph completion](su4-old-source-graph-completion.md) supplies \((f_{\rm o},c)\in X_{-1}\) from the admitted old field, normalized coefficient and full residual. Here the proper part of \(X_{-1}\) has weight \(\langle x,y\rangle^{-1}\); the probe part has weight \(\langle y\rangle^{-1}\). This is a total source weight, not an assumed stronger outer weight on the proper coefficient.

Fix a compact real parent window \(I\), put \(E_*=\sup I\), and choose \(\delta>0\). Let \(\kappa\) and its larger padding \(\kappa_+\) be smooth functions of the original \(T_y\), with

$$
\operatorname{supp}\kappa\subset
\{E_*+2\delta<T_y<L_*\},\qquad
\kappa_+=1\ \text{near }\operatorname{supp}\kappa,\qquad
\operatorname{supp}\kappa_+\subset
\{T_y>E_*+\delta\}.
\tag{4}
$$

Both have compact momentum support. Take \(|\operatorname{Im}z|\le\delta/4\) and \(\operatorname{Re}z\in I\). On these fibers the shifted child parameter belongs to a fixed compact negative interval, separated from the spectrum of \(h_3\ge0\). This is a gapped part of the same original spectator realization. No new boundary convention is chosen. Constants may depend on \(\delta\) and \(L_*\); neither a limit \(\delta\downarrow0\) nor a uniform sum of expanding momentum bands is asserted.

The cutoff in (4) acts on the entire coarse fiber, including every proper and probe coordinate. It is retained to the right of each physical neck current. It is not moved through a conic cutoff or applied as an inner momentum cap to a general child vector.

## Mixed weight through the gapped inverse

Write

$$
\rho_3=\langle X_3\rangle,\qquad r_y=\langle y\rangle,\qquad
\mathcal V=D((L+1)^{1/2}),\qquad
\mathcal V_{a,b}=\{u:\rho_3^a r_y^b u\in\mathcal V\},
\qquad
\mathcal Y_{a,b}=(\mathcal V_{-a,-b})^*.
\tag{5}
$$

The bounded source penalty gives the same unweighted form domain for \(K\). The product-rule definition in (5) includes all charge commutators of its weights. On every fixed compact negative child-parameter interval, the original gapped inverse has

$$
(h_3-\lambda)^{-1}:\mathcal Y_{3,a}\longrightarrow
\mathcal D_{3,a},
\qquad |a|<3/2,
\tag{6}
$$

uniformly, including its fixed finite parameter derivatives. Here \(\mathcal D_{3,a}\) is the complete child charge form with weight \(\rho_3^a\).

For clarity, (6) does not follow by commuting a weight with \(h_3\). Use instead the slowly varying equivalent weight
\[
w_A(X_3)=(1+|X_3|^2/A^2)^{a/2}.
\]
Its logarithmic first derivative is \(O_a(A^{-1})\). The local charge product rule makes \(w_AH_3w_A^{-1}-H_3\) a form perturbation with bound \(O_a(A^{-1})\), plus its quadratic \(O_a(A^{-2})\) term.

The original penalty has the same small conjugation property. For a proper column, insert the corresponding source weight \(w_A(x)\), evaluated at its genuine scalar-pair base in the same physical metric, and write the exact defect as
\[
w_A(X_3)C_{\rm p}w_A(x)^{-1}-C_{\rm p}.
\]
Its kernel contains the difference of the two scalar weights. The actual positive profile, normal section and original cutoff retain their fixed moments; their weighted Cauchy–Schwarz estimate bounds this defect, and its reflected counterpart, by a quantity tending to zero as \(A\to\infty\). One can split the profile variables at a fixed radius first: the bounded part uses the \(A^{-1}\) derivative bound, and the tail uses a moment strictly larger than \(|a|\). The same argument applies to \(B_3\), which has every fixed child moment. Thus
\[
\|w_AC_3C_3^*w_A^{-1}-C_3C_3^*\|\longrightarrow0.
\]
All original proper and probe summands are included. There is no projection onto the kernel of an individual penalty block.

Choose \(A\) large compared with the fixed negative-energy gap. The conjugated form remains uniformly invertible. Since \(w_A\) and \(\rho_3^a\) are equivalent for this fixed \(A\), this proves (6). Its parameter derivatives follow by inserting further gapped inverses in the same weighted form realization. The restriction \(|a|<3/2\) stays strictly inside the original finite-profile moment budgets and is sufficient below.

After the spectator Fourier transform, the multiplier is
\[
G(p_y,z)=\kappa_+(|p_y|^2/2)
\bigl(h_3+|p_y|^2/2-z\bigr)^{-1}.
\]
Its first \(p_y\) derivatives have the same bounds (6), because \(p_y\) stays in a fixed compact set. Multiplication by \(y_j\) is differentiation in \(p_{y,j}\). The multiplier and its first derivatives therefore give the positive outer-weight-one bound; reflection gives the negative outer-weight-one bound. The spectator derivative in the form graph is bounded by the same compact momentum support. Consequently

$$
\boxed{
G_K(z)\kappa_+(T_y):
\mathcal Y_{a,-1}\longrightarrow\mathcal V_{a,-1},
\qquad |a|<3/2.
}
\tag{7}
$$

This family is norm continuous, indeed holomorphic across \(I\), in the displayed spaces. The proof uses the actual complete \(h_3\), including all its point and continuous components.

## Original source before propagation

The normalized source in (2) has the established inner placement

$$
F_3(\lambda):L^2_b(x)\longrightarrow\mathcal Y_{3,b+5/2}.
\tag{8}
$$

This is equation (5) of the complete-child lift. On the compact negative chart (4), the same original formula and its fixed parameter derivatives obey (8): its massive and genuine-fast denominators are uniformly separated from zero. The fixed core and all dressing currents stay in \(F_3\). This is the normalized source \(F_3=E_3D_3^{-1/2}\), not the unfiltered defect acting on an arbitrary undifferentiated fine field.

For every

$$
1<q<3/2,
\tag{9}
$$

the actual product source satisfies

$$
\boxed{
\kappa(T_y)r_0(z)\in\mathcal Y_{q,-1},\qquad
\|\kappa r_0(z)\|_{\mathcal Y_{q,-1}}
\le C_q\bigl(
\|f_{\rm o}\|_{L^2_{-1}(x,y)}
+\|c\|_{L^2_{-1}(y)}
\bigr).
}
\tag{10}
$$

Here is the required total-to-mixed step for the proper source. With \(r_x=\langle x\rangle\), write exactly
\[
f_{\rm o}=r_x f_x+r_y f_y,\qquad
f_x=\frac{r_x}{r_x^2+r_y^2}f_{\rm o},\qquad
f_y=\frac{r_y}{r_x^2+r_y^2}f_{\rm o}.
\]
Both \(f_x\) and \(f_y\) have ordinary Hilbert norm bounded by \(C\|f_{\rm o}\|_{L^2_{-1}(x,y)}\). For the first term, (8) with \(b=-1\) gives the child weight \(3/2\), hence every \(q\) in (9); the additional factor \(r_y^{-1}\) is bounded. For the second term, (8) with \(b=0\), and the first momentum derivative of the compactly cut multiplier, bound
\[
r_y^{-1}\rho_3^q\kappa F_{3,y}(z)r_y.
\]
The same argument is valid at the form-dual endpoint, using its represented first-charge terms. This proves the proper contribution without assuming an outer negative norm of \(f_{\rm o}\).

The probe contribution follows from its fixed child moments and the same smooth outer multiplier. In particular no inner cap or spectral projection is inserted on \(c\).

Combining (7) and (10) gives a new graph estimate for the actual regular field:

$$
\boxed{
\|\kappa(T_y)u_0(z)\|_{\mathcal V_{q,-1}}
\le C_q\|(f_{\rm o},c)\|_{X_{-1}},
\qquad 1<q<3/2.
}
\tag{11}
$$

The full old constraint (3) can now be used through its already proved graph completion to bound the right side. It does not need to make \(r_{\rm o}\) positive.

## Literal continuous-complement current

Let \(P_M\) be the unchanged complete finite point band of the original \(H_3\), and \(Q_M=1-P_M\), as in [old point difference source](su4-old-point-difference-source.md). Its fixed point and charge moments below \(5/2\) imply
\[
Q_M:\mathcal V_{q,-1}\longrightarrow\mathcal V_{q,-1}
\]
for (9). This is a weighted finite-rank subtraction after propagation. It does not commute \(Q_M\) with \(h_3\), \(C_3\), or a physical cutoff.

Let \(\chi\) be an original homogeneous comparable-neck cutoff, with its actual larger padding, satisfying on its derivative support

$$
\rho_3\asymp r_y\asymp R,\qquad
|d\chi|\le CR^{-1},\qquad |d^2\chi|\le CR^{-2}.
\tag{12}
$$

Keep the original outer physical embedding \(J_{\rm o}\) in the source slot. Define

$$
\Phi_{\rm ell}(z)=
J_{\rm o}[L,\chi]Q_M\kappa(T_y)u_0(z).
\tag{13}
$$

Every factor has its literal order. In particular \(\kappa\) is not commuted through \(\chi\), and \(Q_M\) stays to the right of the current.

The complete product charge identity
\[
[L,\chi]=S[S,\chi]+[S,\chi]S
\]
gives the annular form bound \(CR^{-1}\). It controls the first term against the full form test and the second using the full charge of the input. No ordinary child derivative is bounded separately. On (12), the mixed weight in (11) is equivalent to \(R^{q-1}\). The one current power therefore gives

$$
\boxed{
\|\Phi_{\rm ell}(z)\|_{\mathcal Y_{4,q}}
\le C_q\|(f_{\rm o},c)\|_{X_{-1}},
\qquad 1<q<3/2.
}
\tag{14}
$$

For every \(t<q\), the map in (14) is compact into \(\mathcal Y_{4,t}\). The exterior tail has norm \(O(R^{t-q})\). On a bounded output region, (11) bounds the complete local form graph, whose bounded physical coefficients give local \(H^1\) compactness. In the first charge-product term the undifferentiated input is locally compact; in the second the local Hilbert output is followed by the compact local Hilbert-to-form-dual inclusion. The original padded embedding preserves these factorizations.

The family is norm continuous in every such strict target weight. This follows first on bounded output regions from the gapped weighted resolvent and source identities, and then globally from the uniform tail estimate. In particular

$$
\boxed{
(f_{\rm o},c)\longmapsto\Phi_{\rm ell}(z):
X_{-1}\longrightarrow\mathcal Y_{4,1}
\quad\text{is compact and norm continuous.}
}
\tag{15}
$$

Bounded weakly convergent actual old source coordinates therefore give strongly convergent sources in weight one, also when \(z\) tends to either selected real side. Their strict physical-reference propagation is compact and continuous in the admitted physical graph. After an admitted original extraction, the complete unpenalized product inverse can use precisely this weight-one source. No independent optical zero is assigned to (13).

## Remaining selected difference

The independent field remains \(\Delta_N=u_0-\pi_N\alpha_c\). The exact current decomposition is

$$
\begin{aligned}
J_{\rm o}[L,\chi]Q_M\Delta_N
={}&\Phi_{\rm ell}
+J_{\rm o}[L,\chi]Q_M(1-\kappa(T_y))u_0\\
&-J_{\rm o}[L,\chi]Q_M\pi_N\alpha_c .
\end{aligned}
\tag{16}
$$

The last term belongs to the original coherent physical assembly; this note neither extracts it from that assembly nor moves \(\kappa\) through \(\pi_N\). The middle term retains the on-shell child sector, all low outer momenta, and the part outside the fixed compact band (4). It has not acquired (14).

The exact full source equation is still
\[
(L-z)(\Delta_N+v_{\rm f}+h_N)
=C_3r_{\rm o}-E_NAr_a-E_NI_{\rm phys}r_s
-(LE_N-E_NH_4)u,
\]
with \(r_a=M_d^{-1}(\xi-j^\sharp f)\), the complete \(M_d\), all cross terms and both global residuals. The new estimate concerns an actual part of its regular old current, rather than an independently chosen inverse for that equation.

Thus one elliptic continuous-child sector now supplies the endpoint source and strong convergence required by the selected transfer. Positive old-residual placement remains a separate issue; the companion [continuous old residual escape](su4-continuous-old-residual-escape.md) addresses that domain question. The on-shell continuous-child current and the full global source remain open.
