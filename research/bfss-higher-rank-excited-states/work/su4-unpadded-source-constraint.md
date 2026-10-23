# SU(4) unpadded source constraint

Date: 2026-10-23. Batch: 086. Status: the actual old child-Schur source and global retained source admit an exact comparison with their original massive normalization, full source metric and cut Gram. The source-constraint identity exposes the persistent operator \(C_3C_3^*\Delta_N\); moving it to the left restores the original unpenalized complete-child product. Both global residuals, the old child-pencil residual, every cut/dressing mismatch and independent old-source incidence remain. No unconditional positive placement or selected inverse for the resulting global difference is asserted. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Actual old source coordinate

Keep the unchanged complete child source and products:

$$
C_3=(\sqrt\gamma I_3,B_3),\qquad
V_3=C_3C_3^*,\qquad
L_c=H_3+T_y,\qquad K_c=L_c+V_3,\qquad
G_K(z)=(K_c-z)^{-1}.
\tag{1}
$$

The proper block in (1) contains every original row, whole-band multiplicity and physical cut. The notation \(I_3\) collects those original columns; it does not normalize their source Gram. The finite child probe retains its spectator identity.

Use the actual normalized old Schur columns of [complete child Schur lift](su4-complete-child-schur-lift.md):

$$
\mathsf D=E_{\mathscr E}+T_x+T_y+\gamma-z,\qquad
A_3=\operatorname{diag}(\mathsf D^{1/2},1),\qquad
P=P_{3,y},\qquad F=F_{3,y}.
\tag{2}
$$

The complete finite energy matrix and the original holomorphic massive branch remain. All formulas are first on the common nonreal form core, and subsequent boundary use retains the original admitted shifted-energy chart and caps.

The literal source identity is

$$
(K_c-z)P=I_3\mathsf D^{1/2}+F.
\tag{3}
$$

For the old coefficient \(t_{\mathrm o}=(f_{\mathrm{old}},c)\), set

$$
\beta_{\mathrm o}=A_3t_{\mathrm o}
=\binom{\mathsf D^{1/2}f_{\mathrm{old}}}{c},
\qquad
v_{\mathrm f}=\sqrt\gamma P f_{\mathrm{old}},
\qquad
r_0=B_3c-\sqrt\gamma Ff_{\mathrm{old}}.
\tag{4}
$$

Equation (3) gives the exact comparison

$$
\boxed{
r_0=C_3\beta_{\mathrm o}-(K_c-z)v_{\mathrm f},
\qquad
U_{\mathrm o}:=u_0+v_{\mathrm f}
=G_K(z)C_3\beta_{\mathrm o},
\quad u_0=G_K(z)r_0.
}
\tag{5}
$$

This recovers the complete old reconstructed child field \(U_{\mathrm o}\); it does not identify it with a global coarse coefficient.

The massive factor in (4) is not dropped. If \(f_{\mathrm{old}}\) has only its normalized \(L^2\) placement, \(\mathsf D^{1/2}f_{\mathrm{old}}\) is naturally a first-order source distribution, not an \(L^2\) source. The actual cut extraction maps the physical form graph into the full opening \(H^1\) graph, as recorded in [filtered fast bootstrap](su3-filtered-fast-bootstrap.md), after equation (8). By duality, \(I_3\) maps opening \(H^{-1}\) sources into the physical form dual. The massive elliptic factor maps weighted \(L^2\) into weighted \(H^{-1}\), while \(P\) has its original \(L^2\)-to-form placement. Thus (5) is meaningful in the original form-source scale without silently adding a derivative to \(f_{\mathrm{old}}\). Stronger Hilbert source assertions require its actual massive graph norm.

Define the old source-constraint residual by

$$
\boxed{
r_{\mathrm o}
 :=\beta_{\mathrm o}-C_3^*U_{\mathrm o}
 =M_{3,y}\beta_{\mathrm o}
 =A_3^{-1}\mathcal L_{3,y}t_{\mathrm o},
\qquad
M_{3,y}=1-C_3^*G_KC_3,\quad
\mathcal L_{3,y}=A_3M_{3,y}A_3.
}
\tag{6}
$$

Every proper–probe and inter-opening entry of the child pencil stays in (6). In particular
\((L_c-z)U_{\mathrm o}=C_3r_{\mathrm o}\).
The old local pencil need not be homogeneous in the coupled problem, so \(r_{\mathrm o}\) is not set to zero.

## Global source and metric

Use exactly the global quantities of [physical fast incidence source](su4-physical-fast-incidence-source.md), equations (2)–(6):

$$
a=PUA,\qquad d=QUA,\qquad
B_A=B+ad^*,\qquad
R_Q^A=(D_{\mathrm f}+dd^*-z)^{-1},
$$
$$
R_{\mathrm f}=(D_{\mathrm f}-z)^{-1},\qquad
M_d=1+d^*R_{\mathrm f}d,\qquad
j=a-BR_{\mathrm f}d.
\tag{7}
$$

Let \(\mathfrak J_c\) inject the complete retained coarse coordinate into the original global row space. Its adjoint extracts that coordinate. Put

$$
\widehat I_c=U^*\mathfrak J_c,\qquad
\mathbf g_c=\mathfrak J_c^*jM_d^{-1}\xi,\qquad
T_c=\mathfrak J_c^*B_AR_Q^Ad.
\tag{8}
$$

Here \(\widehat I_c\) is the actual synthesis of this global row. The exact Feshbach source identity, with its full source inverse, gives

$$
\boxed{
jM_d^{-1}=a-B_AR_Q^Ad,\qquad
\mathbf g_c=\widehat I_c^*A\xi-T_c\xi.
}
\tag{9}
$$

For clarity, the retained metric and fast pieces in \(T_c\) are exactly

$$
T_c
=\mathfrak J_c^*a(1-M_d^{-1})
+\mathfrak J_c^*BR_{\mathrm f}dM_d^{-1}.
\tag{10}
$$

The known map \(M_d^{-1}-1:X_b\to X_{b+1}\) is the actual global source gain from [coherent regular response](su4-coherent-regular-response.md), equation (15). Together with the original source column, it gives one weight for the first term of (10). At critical \(b=-1\) that reaches weight zero; at \(b=-\sigma\) it reaches \(1-\sigma<1/2\). This gain alone therefore does not place the complete gate discrepancy in the required positive hybrid source. The second term of (10) retains its original off-diagonal form block and global fast inverse; it is not estimated by deleting \(B\) or a cross entry of \(M_d\).

## Literal source and cut mismatch

Let \(q\) be the actual old coarse source inclusion into the original global source coordinates. Let \(I_c\) be its actual physical child lift. Keep any existing discrepancy explicitly:

$$
\mathcal E_A=Aq-I_cC_3,\qquad
D_c=I_c-\widehat I_c.
\tag{11}
$$

For the exact inclusion \(Aq=I_cC_3\) of [deep child return source](su4-deep-child-return-source.md), equation (2), \(\mathcal E_A=0\). Its more general original-column mismatch is the one retained in that note's equation (15a). Neither \(D_c\) nor \(\mathcal E_A\) is set to zero merely because the columns describe the same channel. Original recuts, dressing and chart transports are included before (11) is formed.

Use reflected adjoints \(T^\sharp(z)=T(\bar z)^*\) for parameter-dependent comparison columns. For fixed original source inclusions this is the usual adjoint. Define the complete gate/source discrepancy row

$$
\mathcal D_N^{\mathrm{src}}
 =\pi_N\widehat I_c^*A-C_3q^\sharp.
\tag{12}
$$

Its selected-source-block entry is exactly

$$
\mathcal D_N^{\mathrm{src}}q
=\pi_N\widehat I_c^*I_cC_3
+\pi_N\widehat I_c^*\mathcal E_A
-C_3q^\sharp q.
\tag{13}
$$

Thus the mixed physical Gram \(\widehat I_c^*I_c\), the original source Gram \(q^\sharp q\), and all other active-source entries of (12) remain. No scalar inverse or polar normalization of these Grams is used.

Equations (5) and (9) now give the actual gate discrepancy without a row inverse:

$$
\boxed{
r_0-\pi_N\mathbf g_c
=C_3(\beta_{\mathrm o}-q^\sharp\xi)
-\mathcal D_N^{\mathrm{src}}\xi
+\pi_NT_c\xi
-(K_c-z)v_{\mathrm f}.
}
\tag{14}
$$

This identifies the source-coordinate matching that would be needed for cancellation. The coordinate \(\beta_{\mathrm o}\) is the old massive source in (4), not \(f_{\mathrm{old}}\), and the global coordinate remains the complete \(\xi\) with \(M_d^{-1}\) retained through (9)–(10).

## Both source constraints

Keep the actual global reconstruction and both residuals:

$$
\begin{aligned}
V&=\mathcal D_Af+QR_Q^Ad\xi,\qquad u=U^*V,\\
r_a&=\xi-A^*u=M_d^{-1}(\xi-j^\sharp f),\\
\eta&=(1-C)V
=(H_\perp-z)^{-1}(1-C)\mathcal I r_s,\\
\alpha_c&=\mathfrak J_c^*V,\qquad
\eta_c^{\mathrm r}=\mathfrak J_c^*\eta.
\end{aligned}
\tag{15}
$$

The original physical coherence projection is \(C=UU^*\). Since \(V=Uu+\eta\), the exact extraction identity is

$$
\widehat I_c^*u=\alpha_c-\eta_c^{\mathrm r},
\qquad
I_c^\sharp u=\alpha_c-\eta_c^{\mathrm r}+D_c^\sharp u.
\tag{16}
$$

Reflecting (11) in the global source constraint gives

$$
q^\sharp r_a=q^\sharp\xi-C_3^*I_c^\sharp u-\mathcal E_A^\sharp u.
\tag{17}
$$

Combine this with (6), and preserve the actual old-versus-global field difference
\(\Delta_N=u_0-\pi_N\alpha_c\). The result is

$$
\boxed{
\begin{aligned}
\beta_{\mathrm o}-q^\sharp\xi
={}&r_{\mathrm o}-q^\sharp r_a\\
&+C_3^*\bigl[
\Delta_N+v_{\mathrm f}
+(\pi_N-1)\alpha_c
+\eta_c^{\mathrm r}-D_c^\sharp u
\bigr]
-\mathcal E_A^\sharp u.
\end{aligned}
}
\tag{18}
$$

Equation (18) is the necessary original-source matching identity. Global coherence controls \(\eta_c^{\mathrm r}\) through \(r_s\); it does not determine \(r_{\mathrm o}\), identify the old and global source coordinates, or erase \(\Delta_N\). The adjoint extraction \(C_3^*\) has its actual weighted source map on the supplied physical graph. It supplies no additional outer moment merely by this identity.

## Persistent unpenalized operator

Keep the remainder of the unpadded residual in its original order:

$$
\mathcal R_N
 =-\pi_N\mathbf r_c
+\pi_N(\mathbf E\alpha)_c
-[K_c,\pi_N]\alpha_c.
\tag{19}
$$

Thus the actual equation from [physical fast incidence source](su4-physical-fast-incidence-source.md), equation (24), is
\((K_c-z)\Delta_N=e_N\), where
\(e_N=r_0-\pi_N\mathbf g_c+\mathcal R_N\).
No part of \(\mathcal R_N\) has been declared positive by this abbreviation.

Substitution of (18) into (14) isolates the persistent full penalty:

$$
\boxed{
\begin{aligned}
e_N-V_3\Delta_N
={}&C_3(r_{\mathrm o}-q^\sharp r_a)
-(L_c-z)v_{\mathrm f}\\
&+V_3\bigl[(\pi_N-1)\alpha_c
+\eta_c^{\mathrm r}-D_c^\sharp u\bigr]
-C_3\mathcal E_A^\sharp u\\
&-\mathcal D_N^{\mathrm{src}}\xi
+\pi_NT_c\xi+\mathcal R_N.
\end{aligned}
}
\tag{20}
$$

In particular the complete difference
\(\Psi_N=\Delta_N+v_{\mathrm f}=U_{\mathrm o}-\pi_N\alpha_c\)
obeys the exact original-child equation

$$
\boxed{
\begin{aligned}
(L_c-z)\Psi_N
={}&C_3(r_{\mathrm o}-q^\sharp r_a)\\
&+V_3\bigl[(\pi_N-1)\alpha_c
+\eta_c^{\mathrm r}-D_c^\sharp u\bigr]
-C_3\mathcal E_A^\sharp u\\
&-\mathcal D_N^{\mathrm{src}}\xi
+\pi_NT_c\xi+\mathcal R_N.
\end{aligned}
}
\tag{21}
$$

This is the actual unpenalized \(H_3+T_y\), with every original child spectral branch. The identity does not manufacture a massive inverse on a complete finite-leaf complement. It explains exactly why the term \(V_3\Delta_N\) cannot be suppressed when comparing the original and modified child products.

All terms on the right of (20)–(21) keep their original mappings. The source column preserves its supplied fixed source weight, with the form-source interpretation explained after (5); the auxiliary correction preserves the supplied residual weight; and the known metric gain in (10) is only one power. Positive placement must come from actual source matching or the retained physical comparison identities, not from the formal subtraction of \(V_3\Delta_N\).

## Selected interpretation

Equations (5), (14) and (18)–(21) first hold on the original nonreal form realization. The admitted old continuation is the one in (2), together with its actual fine column \(v_{\mathrm f}\). The global continuation and extraction retain their own same-side requirement. The distributional equation (21) alone does not identify \(\Psi_N\) with a selected original-product inverse of its right side.

Every original cap remains on the coordinate where the old or global construction placed it. The massive factor and \(C_3\) commute with the genuine outer kinetic operator, but \(\pi_N\), \(I_c\), \(\widehat I_c\), and their Gram discrepancies are not moved through a cap. Source coefficients from different old siblings retain their separate residuals \(r_{\mathrm o,j}\) and source differences. Their incidence is not replaced by the global \(r_s\).

The completed source comparison is (14), with the constraint refinement (18) and the persistent-operator identity (20)–(21). It keeps \(M_d\), both global residuals, the complete old child pencil and the literal cut/source mismatch. It does not assign separate optical zero, positive source placement, or an independent row inverse to any one summand.
