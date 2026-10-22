# Binary source adjoint reduction

Date: 2026-10-22. Batch: 076. Status: an exact adjoint reduction of the original Gaussian contact family, retaining its physical complement and the distinction between tubular and full-space spectral filters. Vanishing of its radial extraction gives an explicit coupled radial equation for the actual degree-five and degree-seven angular components. An exact source-conditioned return equation identifies the remaining local Cauchy and Schur quantities. No injectivity or uniform return bound is proved.

The unit [ENTRY](../ENTRY.md) was read in full. This continues the actual fixed-operator family in [source family point coupling](binary-source-family-point-coupling.md), not an arbitrary Gaussian or incoming boundary family. The original operators are those of [fixed-type crossing packet](fixed-type-crossing-packet.md), [second-order band dressing](second-order-band-dressing.md) and [complete contact higher-pair observation](complete-contact-higher-pair-observation.md#unchanged-physical-preparation). No previous certificate was rerun.

## Result

Let \(\psi\) be an actual full-space physical eigenvector,

$$
\mathbb H_h\psi=\lambda\psi,
\qquad \psi\in\mathscr H_{\Lambda,-},
\qquad \Lambda=(6,6,6,0).
\tag{1}
$$

Keep the original source realization fixed as in the preceding note. Its unnormalized radial map has an exact factorization

$$
\mathcal L_h=\mathcal E\mathcal J_2V_h\mathfrak F_h
\kappa\Phi_h.
\tag{2}
$$

Here \(\mathcal E\) is the original full-space realization of the tube; \(\kappa(q)\) is the original fixed radial normal-position cutoff; and \(\Phi_h\) is the original tangential Gaussian/odd-Hermite and angular insertion, with the fixed normalized lift, before that normal cutoff. The uncut Fourier insertion is an isometry in the auxiliary contact \(L^2\) space; \(\kappa\Phi_h\) maps into the actual regular chart. Its radial momentum input may be regarded as all of \(L^2(\mathbb R_+,dr)\); the actual family still uses its original annular multiplier \(\zeta\). No isometry of the cut insertion is assumed.

The unitary factor and the remaining fixed filter are

$$
V_h=U_{\mathrm{nf}}T_\rho D_h(-\rho,0),
\qquad \rho=h^{5/16}.
\tag{3}
$$

All additional original fixed phase-space and inner-energy filters remain in \(\mathfrak F_h\). If one originally occurs between two factors in (3), moving it to the right means conjugating it by the intervening unitaries, exactly. Thus \(\mathfrak F_h\) need not be self-adjoint or commute with a generator. Equation (2) is a factorization of the original ordered map, not deletion or reordering of a filter without its conjugation.

Define the exact pullback

$$
z=\mathfrak F_h^*V_h^*\mathcal J_2^*\mathcal E^*\psi.
\tag{4}
$$

The source-family kernel is precisely

$$
\zeta\,\Phi_h^*\kappa z=0.
\tag{5}
$$

The compact normal support supplied by \(\kappa\) strengthens (5) to

$$
\boxed{\Phi_h^*\kappa z=0
\quad\text{on every radial momentum }r>0.}
\tag{6}
$$

This continuation is a consequence of the actual cutoff. It introduces no new preparation.

## Exact adjoint

Distinguish the tubular Dirichlet operator \(H_\Omega\) from the full-space \(\mathbb H_h\). Use the exact retained isometry \(I\), \(P=II^*\), \(Q=1-P\), and the actual form blocks

$$
H_\Omega=
\begin{pmatrix}A&C^*\\ C&D\end{pmatrix},
\qquad
DX-XA=C\,\rho_A(A),
\qquad
N=(1+X^*X)^{-1/2}.
\tag{7}
$$

All of \(Q\), \(D\) and \(X\) are the complete operators of the original dressing. The physical complement has not been replaced by a finite oscillator model. Write the dressing isometry as

$$
W_{\mathrm{dress}}=(I-X)N,
\qquad
\mathcal J_2=\chi(H_\Omega)W_{\mathrm{dress}}\phi(B_{\mathrm{eff}}).
\tag{8}
$$

Here \(X\) maps the retained space into \(Q\mathscr H_\Omega\), so \(I-X\) means the two-component graph column. Taking its exact adjoint gives

$$
\boxed{
z=\mathfrak F_h^*V_h^*
\phi(B_{\mathrm{eff}})N(I^*-X^*Q)
\chi(H_\Omega)\mathcal E^*\psi.
}
\tag{9}
$$

In particular, one cannot replace \(\chi(H_\Omega)\mathcal E^*\psi\) by \(\chi(\lambda)\mathcal E^*\psi\). The eigenvalue equation in (1) belongs to the full-space operator, while \(\mathcal E^*\psi\) need not satisfy the tubular Dirichlet boundary condition.

Let \(\eta\) be a smooth interior physical cutoff in the tube, equal to one on a smaller neighborhood under consideration. Set

$$
u_\eta=\eta\mathcal E^*\psi,
\qquad
r_\eta=[\mathbb H_h,\eta]\psi\big|_\Omega.
\tag{10}
$$

Then \(u_\eta\in D(H_\Omega)\) and

$$
(H_\Omega-\lambda)u_\eta=r_\eta.
\tag{11}
$$

The source \(r_\eta\) contains the full value and derivative of the eigenfield on the cutoff collar. In flat physical coordinates its differential expression is

$$
r_\eta=-h^2\nabla\eta\cdot\nabla\psi
-\frac{h^2}{2}(\Delta\eta)\psi.
\tag{12}
$$

The invariant coordinate realization has the equivalent actual conormal and density terms.

Define the bounded divided difference

$$
\chi^{[1]}_\lambda(x)=
\begin{cases}
[\chi(x)-\chi(\lambda)]/(x-\lambda),&x\ne\lambda,\\
\chi'(\lambda),&x=\lambda.
\end{cases}
\tag{13}
$$

Functional calculus and (11) give the exact identity

$$
\begin{aligned}
\chi(H_\Omega)\mathcal E^*\psi
&=\chi(\lambda)u_\eta+\beta_{\eta,\lambda}(\psi),\\
\beta_{\eta,\lambda}(\psi)
&=\chi^{[1]}_\lambda(H_\Omega)r_\eta
+\chi(H_\Omega)(1-\eta)\mathcal E^*\psi.
\end{aligned}
\tag{14}
$$

The second line retains both the local Cauchy source and the nonlocal filter tail. It is not an asymptotic error declaration. If the original realization also includes a physical cutoff in \(\mathcal E\), its adjoint remains in \(\mathcal E^*\psi\) and its commutator is included in (10)–(14).

## Physical Schur equation

Write

$$
f_\eta=I^*u_\eta,\quad q_\eta=Qu_\eta,\quad
r_P=I^*r_\eta,\quad r_Q=Qr_\eta.
\tag{15}
$$

The exact equations, in the actual retained/complementary form pairing, are

$$
(A-\lambda)f_\eta+C^*q_\eta=r_P,
\qquad
Cf_\eta+(D-\lambda)q_\eta=r_Q.
\tag{16}
$$

For \(\lambda\) in the original energy window below the actual complementary gap \(d\), set \(R_D(\lambda)=(D-\lambda)^{-1}\). Then

$$
\begin{aligned}
q_\eta&=R_D(\lambda)(r_Q-Cf_\eta),\\
\bigl(A-\lambda-C^*R_D(\lambda)C\bigr)f_\eta
&=r_P-C^*R_D(\lambda)r_Q.
\end{aligned}
\tag{17}
$$

The inverse in (17) is only the already gapped full physical complement. No inverse for the retained Schur operator is assumed. Outside this gap regime, (16) remains the relevant coupled equation; (17) is not used through a pole of \(D-\lambda\).

Combining (9), (14) and (17) gives the actual variable seen by the source:

$$
\begin{aligned}
z=\mathfrak F_h^*V_h^*\phi(B_{\mathrm{eff}})N
\Bigl\{&
\chi(\lambda)\bigl[
(1+X^*R_D(\lambda)C)f_\eta
-X^*R_D(\lambda)r_Q\bigr]\\
&+(I^*-X^*Q)\beta_{\eta,\lambda}(\psi)
\Bigr\}.
\end{aligned}
\tag{18}
$$

Thus the extraction is not a bare \(T\)-occupation coefficient. It sees the actual dressed retained component, a forced complementary contribution and the complete filter/collar term, followed by the exact normal-form and shrinking endpoint pullback. Neither \(\phi(B_{\mathrm{eff}})\) nor \(\mathfrak F_h\) has been inverted.

All global binary thresholds and other physical channels of \(\psi\) remain in its restricted field and its Cauchy data. The local complementary gap in (17) does not eliminate any global threshold tower or supply a global limiting-absorption estimate. Constants may depend on the actual gap, local realization, \(\lambda\) and \(h\).

## Radial differential constraint

Read the next formulas in the original normalized fixed-type multiplicity space, or componentwise in \(V_\Lambda\) after the adjoint physical lift. Let \(g_h(R-R_0,C)\) be the actual normalized even/odd tangential envelope, including its fixed tangential cutoff. Form

$$
w(q)=\kappa(q)
\int\overline{g_h(R-R_0,C)}\,z(R,C,q)\,dR\,dC.
\tag{19}
$$

The contraction includes the original density, frame and fixed-type normalization already present in \(\Phi_h^*\); no scalar polarization is substituted. The function \(w\) has compact support in \(q\in\mathbb R^8\). Its Fourier transform is entire in the complex normal momentum. Up to the original fixed normalization,

$$
(\Phi_h^*\kappa z)(r)
=\Omega_7^{-1/2}r^{7/2}
\int_{S^7}T(\omega)^*\widehat w_h(r\omega)\,d\omega.
\tag{20}
$$

After removing the positive factor \(r^{7/2}\), the right side is entire in the complex scalar \(r\). Its vanishing on the nonempty annular interior where \(\zeta\ne0\) proves (6).

The actual source has precisely the two angular pieces

$$
T=T_5+T_7,\qquad
T_5(x)=\frac1{18}\sum_iJ_i\partial_iC_6(x),
\qquad
T_7(x)=J_xC_6(x)-|x|^2T_5(x),
\tag{21}
$$

as in [the compensated angular calculation](fixed-type-crossing-packet.md#compensated-angular-operator). The degrees are \(5\) and \(7\); their squared sphere-norm fractions are \(1/3\) and \(2/3\). These are source components only. The field \(z\), the Schur equation and every transport above retain all allowed angular, fast and Clifford components.

For a homogeneous harmonic \(T_l\) in dimension eight,

$$
\int_{S^7}T_l(\omega)^*e^{-irs\omega\cdot\theta/h}\,d\omega
=(2\pi)^4(-i)^l(rs/h)^{-3}
J_{l+3}(rs/h)\,T_l(\theta)^*.
\tag{22}
$$

The Bessel expansion therefore gives the exact moments

$$
M_{l,k}
=\int_{\mathbb R^8}|q|^{2k}T_l(q)^*w(q)\,dq.
\tag{23}
$$

At radial Fourier degree \(5+2m\), the two contributions in (22) have the same phase and common power of \(2\). Their factorial denominators are \(m!\Gamma(m+9)\) and \((m-1)!\Gamma(m+10)\). Consequently (6) is equivalent to

$$
\boxed{
M_{5,0}=0,\qquad
M_{5,m}+\frac{m}{m+9}M_{7,m-1}=0
\quad(m\ge1).
}
\tag{24}
$$

In particular these are coupled moments, not independent vanishing of the two angular fields.

Set

$$
a_l(s)=\int_{S^7}T_l(\omega)^*w(s\omega)\,d\omega,
\qquad s>0.
\tag{25}
$$

Then \(M_{5,m}=\int s^{2m+12}a_5(s)\,ds\) and \(M_{7,m-1}=\int s^{2m+12}a_7(s)\,ds\). The compactly supported radial distribution defined by (24) gives

$$
\boxed{
(s\partial_s-5)a_5(s)
+(s\partial_s+13)a_7(s)=0
\quad(s>0).
}
\tag{26}
$$

For smooth pullbacks this is an ordinary differential identity. More generally it is distributional, with the natural radial \(L^2(s^7ds)\) condition inherited from (19). One way to see it is to write \(b=a_5+a_7\): the moments in (24) annihilate
\(-\tfrac12\partial_s(s^{13}b)+9s^{12}a_5\).
After the change of variable \(s^2\), compact-support moment uniqueness gives its vanishing away from the origin. The radial \(L^2\) condition excludes the homogeneous term \(s^{-13}\).

Equivalently,

$$
a_7(s)
=18s^{-13}\int_0^s\tau^{12}a_5(\tau)\,d\tau-a_5(s).
\tag{27}
$$

The condition \(M_{5,0}=0\) supplies the necessary outer compact-support compatibility. Equations (26)–(27) display the allowed radial cancellation. They do not prove that such a profile arises from an eigenvector, but they show exactly what the actual source kernel requires of any eigenvector pullback.

## Source-conditioned return

There is also an exact equation for the entire pulled-back field, before taking the tangential average (19). The original bounded intertwining defect is

$$
\mathcal R_2=H_\Omega\mathcal J_2-\mathcal J_2B_{\mathrm{eff}},
\qquad \|\mathcal R_2\|\le Ch^3.
\tag{28}
$$

Define the actual self-adjoint conjugate

$$
A_c=V_h^*B_{\mathrm{eff}}V_h,
\quad
z_\eta=\mathfrak F_h^*V_h^*\mathcal J_2^*u_\eta,
\quad
z_\partial=\mathfrak F_h^*V_h^*\mathcal J_2^*(1-\eta)\mathcal E^*\psi.
\tag{29}
$$

Thus \(z=z_\eta+z_\partial\). Taking the adjoint of (28), using (11), and retaining the filter commutator gives

$$
\begin{aligned}
(A_c-\lambda)z_\eta={}&
\mathfrak F_h^*V_h^*\mathcal J_2^*r_\eta
-\mathfrak F_h^*V_h^*\mathcal R_2^*u_\eta\\
&+[A_c,\mathfrak F_h^*]V_h^*\mathcal J_2^*u_\eta
=:d_\eta(\psi).
\end{aligned}
\tag{30}
$$

In particular, no small grade is assigned merely from the notation to \([A_c,\mathfrak F_h^*]\). It is a commutator of the original fixed factors.

Use a different projection from the physical fast split (7). On the actual retained Hilbert space, define

$$
B_{\mathrm{src}}=\kappa\Phi_h,\qquad
P_{\mathrm{src}}
=\operatorname{proj}\overline{\operatorname{ran}B_{\mathrm{src}}},
\qquad
Q_{\mathrm{src}}=1-P_{\mathrm{src}},\qquad u=z.
\tag{31}
$$

This projection is determined by the actual cutoff, Gaussian/odd-Hermite envelope and angular source map. It uses the closure of the range, not an inverse of the cut source Gram. Equation (6) says \(B_{\mathrm{src}}^*u=0\), hence \(u=Q_{\mathrm{src}}u\). Its complete forcing is

$$
\begin{aligned}
(A_c-\lambda)u
&=d_\eta(\psi)+(A_c-\lambda)z_\partial\\
&=:d_{\mathrm{src}}(\psi).
\end{aligned}
\tag{32}
$$

The last term is retained as the actual nonlocal boundary pullback; it is not declared zero because the original seed is localized. Equations (30)–(32) hold on the inherited graph domains, or equivalently as form/distribution identities before taking any additional graph norm.

For the projected system, require the actual regularity
\(u\in D(A_c)\cap\operatorname{Ran}Q_{\mathrm{src}}\) and
\(d_{\mathrm{src}}(\psi)\in L^2\).
Then the \(L^2\) orthogonal projections can be applied to (32), giving the source-conditioned return system

$$
\boxed{
\begin{aligned}
Q_{\mathrm{src}}(A_c-\lambda)Q_{\mathrm{src}}u
&=Q_{\mathrm{src}}d_{\mathrm{src}}(\psi),\\
P_{\mathrm{src}}A_cQ_{\mathrm{src}}u
&=P_{\mathrm{src}}d_{\mathrm{src}}(\psi).
\end{aligned}
}
\tag{33}
$$

The second line is the actual return from all unobserved pulled-back components to the original radial source. Its first line retains the full complementary equation. No assertion that \(Q_{\mathrm{src}}\) preserves all of \(D(A_c)\) is needed: here \(Q_{\mathrm{src}}u=u\). If this actual regularity has not been established, retain (30)–(32) as distributional identities without applying \(P_{\mathrm{src}}\) or \(Q_{\mathrm{src}}\). A version on another graph or dual graph requires a separate proof that these projections extend boundedly there; an arbitrary distributional projection is not defined by their \(L^2\) construction. The physical fast complement in (7), which is a different complement, remains in (18), (28), and the Cauchy terms. No finite angular or Clifford closure has been imposed.

## Conditional local bridge

Equations (18) and (33) specify concrete quantities which a local injectivity argument would have to control. For example, on a chosen common graph space of these actual localized fields, define the return form

$$
\mathfrak q_{\lambda,h}[u]
=\|Q_{\mathrm{src}}(A_c-\lambda)Q_{\mathrm{src}}u\|^2
+\|P_{\mathrm{src}}A_cQ_{\mathrm{src}}u\|^2,
\qquad u=Q_{\mathrm{src}}u.
\tag{34}
$$

Use the \(L^2\) domain and forcing requirement stated before (33). Different compatible graph norms may be used only after justifying the projection extensions just specified. For an actual eigenfield satisfying that regularity and lying in the source kernel, (33) gives
\(\mathfrak q_{\lambda,h}[u]=\|d_{\mathrm{src}}(\psi)\|^2\).
A sufficient source-conditioned coercive bridge would consist of

$$
\begin{aligned}
\mathfrak q_{\lambda,h}[u]&\ge c_{\lambda,h}\|u\|^2,
\qquad c_{\lambda,h}>0,\\
\|d_{\mathrm{src}}(\psi)\|&\le\varepsilon_{\lambda,h}\|u\|,
\qquad \varepsilon_{\lambda,h}<\sqrt{c_{\lambda,h}},\\
\|\psi\|_{\mathcal O}&\le C_{\lambda,h}\|u\|
\end{aligned}
\tag{35}
$$

for a nonempty interior physical neighborhood \(\mathcal O\) and for the actual source-kernel eigenfields under consideration. Then (33)–(35) force \(u=0\) and \(\psi|_{\mathcal O}=0\). The last line is itself a full local reconstruction estimate: it must control the complementary Schur field, filter kernels, and all components lost by the fixed Gaussian/angular extraction. It is not furnished by normalization of the source.

This formulation is tied to the actual original source through \(\Phi_h,V_h,\mathfrak F_h,\mathcal J_2\). In particular its second line requires control of the explicit collar/Cauchy terms in (30)–(32), not a hypothetical complete incoming-port observation. The bounded \(O(h^3)\) defect in (28) alone supplies only an absolute term \(Ch^3\|\psi\|\); it does not establish the relative absorption in (35). Similarly, the gapped inverse in (17) controls \(q_\eta\) only in terms of both \(f_\eta\) and the actual forcing \(r_Q\).

No inequality in (35) is claimed here. Its constants may grow with \(h^{-1}\), approach a local resonance, or depend on the full physical boundary data. The exact new information is (18), the coupled radial condition (24)–(27), and the explicit return system (33). These isolate the additional local differential/Cauchy control needed to turn the actual source-family kernel into vanishing of a full physical field.
