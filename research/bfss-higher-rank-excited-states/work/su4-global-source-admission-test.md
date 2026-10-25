# SU(4) global source admission test

Date: 2026-10-25. Batch: 107. Status: the original global residual norm imposes a quantitative source test on every literal coarse extraction. On an admitted padding plateau, the nonzero leading-source test of batch 106 forces the full coupled norm to grow at least as \(R^\sigma\), even though its raw product-row norms are bounded. The exact reconstruction of a proposed physical field is also identified: simply taking \(\xi=A^*u\) and \(f=PUu\) generally removes a forced fast response and does not set the defined source residual to zero. The complete fast metric, source Gram and incidence correction remain. The unit [entry](../ENTRY.md) was read fully; current status and next step 5 were consulted.

The lower bound below is conditional only on the explicit physical test placement stated in its own section. It does not assume that a partition sibling \(\chi_c\) equals one, and does not construct a global field from an arbitrary product coefficient. Independent old coordinates retain their separate pencil equations and positive mixed residual norms.

## Original quantitative norm

Use the original notation of [global incidence residual](su4-global-incidence-residual.md) and [coupled fast source gain](su4-coupled-fast-source-gain.md):

\[
\begin{gathered}
U^*U=1,\quad C=UU^*,\quad P+Q=1,\quad
A_\chi=UA=a+d,\\
R_{\rm f}=(D_{\rm f}-z)^{-1},\quad
R_Q^A=(D_{\rm f}+dd^*-z)^{-1},\quad B_A=B+ad^*,\\
M_d=1+d^*R_{\rm f}d,\qquad j=a-BR_{\rm f}d,\\
\mathcal D=\binom1{-R_{\rm f}B^*},\qquad
\mathcal D_A=\binom1{-R_Q^AB_A^*},\qquad
\mathcal I=\binom10.
\end{gathered}
\tag{1}
\]

All inverses in (1) are the one original global fast inverse or its actual penalized version. The source metric is the full \(M_d\), including every proper/probe and cross-path entry. Reflection is \(T^\sharp(z)=T(\bar z)^*\).

The admitted reconstruction and its residuals are

\[
\begin{aligned}
V&=\mathcal D_Af+Q R_Q^Ad\xi,\qquad u=U^*V,\\
r_a&=M_d^{-1}(\xi-j^\sharp f)=\xi-A^*u,\\
r_s&=\mathcal S_Af-jM_d^{-1}\xi,\qquad
\mathcal S_A=\mathcal S+jM_d^{-1}j^\sharp.
\end{aligned}
\tag{2}
\]

For fixed \(1/2<\sigma<1\), the uniform-weight part of the supplied coupled norm is exactly the sum used in the cited fast-source note, equations (2)–(4):

\[
N_{\rm g}
=\|f\|_{\mathscr V_{-1}}+\|\xi\|_{X_{-1}}
+\|r_a\|_{X_\sigma}+\|r_s\|_{\mathscr Y_\sigma}.
\tag{3}
\]

The subsequent norm \(N\) also contains the supplied independent old graph and positive mixed old-residual terms. A stronger original hybrid norm bounds (3); the argument needs only \(N_{\rm g}\le CN\). The physical and source norms in (3) use their original metrics. No diagonal source normalization is made.

The exact source constraint and its quantitative consequence are

\[
\boxed{
F:=(H_4-z)u=Ar_a+I_{\rm phys}r_s,
\qquad I_{\rm phys}=U^*\mathcal I,
\qquad
\|u\|_{\mathcal D_{4,-1}}+\|F\|_{\mathcal Y_{4,\sigma}}
\le CN_{\rm g}.
}
\tag{4}
\]

In particular the physical forcing in (4) is positively weighted. An arbitrary row equation with a weight-zero residual does not supply this norm. Cancellation between the two residual legs cannot conceal a large \(F\) from (3), since both original source maps in (4) are bounded on the displayed positive spaces.

## Proposed physical field and missing fast forcing

Let \(u\) now be a proposed physical nonreal form field, or an admitted weighted completion of such fields, and put \(F=(H_4-z)u\). Its exactly coherent lift is \(v=Uu\). First try
\[
f=Pv,\qquad \xi=A^*u.
\]
The actual reference fast equation is
\[
B_A^*f+(D_{\rm f}+dd^*-z)Qv=d\xi+QUF.
\]
Consequently the reconstruction prescribed by (2) is

\[
\boxed{
\begin{aligned}
k_A&=Q R_Q^AQUF,\\
\widetilde V&=\mathcal D_Af+Q R_Q^Ad\xi=v-k_A,\\
\widetilde u&=U^*\widetilde V=u-U^*k_A,\\
\widetilde r_a&=d^*R_Q^AQUF,\qquad
\widetilde r_s=PUF-B_AR_Q^AQUF=\mathcal D_A^\sharp UF.
\end{aligned}
}
\tag{5}
\]

Thus \(\xi=A^*u\) does not generally set the residual of the reconstructed field to zero: that residual is \(\xi-A^*\widetilde u\). Nor does (5) generally reconstruct the proposed \(u\). The omitted source is precisely its original fast forcing \(QUF\).

The incidence is retained as well. With \(\Lambda^*\Lambda=1-C\),
\[
(1-C)\widetilde V=-(1-C)k_A,
\qquad \Lambda\widetilde V=-\Lambda k_A.
\]
This is the same auxiliary residual correction as in the original incidence equation. It is not legitimate to impose zero incidence independently after dropping \(k_A\).

## Canonical zero-source-residual completion

At the fixed retained coordinate \(f=PUu\), the choice which really sets \(r_a=0\) is
\[
\xi_0=j^\sharp f.
\]
Keeping the full metric gives the exact cancellation
\[
B_A^*-dj^\sharp=(1+dd^*R_{\rm f})B^*,
\qquad R_Q^A(1+dd^*R_{\rm f})=R_{\rm f}.
\]
Therefore

\[
\boxed{
\begin{aligned}
V_0&=\mathcal D_Af+Q R_Q^Ad\xi_0=\mathcal D f,\\
u_0&=U^*\mathcal D f,\qquad r_{a,0}=0,\qquad r_{s,0}=\mathcal S f,\\
u-u_0&=U^*Q R_{\rm f}QUF,\qquad
\mathcal S f=PUF-BR_{\rm f}QUF=\mathcal D^\sharp UF.
\end{aligned}
}
\tag{6}
\]

Here \(u_0\) denotes this canonical global completion only, not an independent old child response. Equation (6) has used the full \(M_d\) through \(\mathcal S_A=\mathcal S+jM_d^{-1}j^\sharp\); it has not replaced it by one.

If the proposed physical field already has \(F\in\mathcal Y_{4,\sigma}\), the actual weighted gapped inverse and original reconstruction maps give

\[
\boxed{
\begin{aligned}
\|u-u_0\|_{\mathcal D_{4,\sigma}}
&\le C\|F\|_{\mathcal Y_{4,\sigma}},\\
N_{\rm g}(f,\xi_0,0,\mathcal S f)
&\le C\bigl(\|u\|_{\mathcal D_{4,-1}}
+\|F\|_{\mathcal Y_{4,\sigma}}\bigr).
\end{aligned}
}
\tag{7}
\]

The first line uses \(R_{\rm f}:\mathscr Y_\sigma\to\mathscr V_\sigma\); no additional form-to-form gain is asserted. The second uses the reflected bound for \(\mathcal D^\sharp\), and \(j^\sharp=A_\chi^*\mathcal D\) in the original source metric. It supplies a concrete admitted global completion with a controlled positive fast difference. It does not reproduce a given field with arbitrary weight-zero forcing at bounded \(N_{\rm g}\).

## Exact criterion for preserving the proposed field

A more general reconstruction preserves the proposed \(u\) precisely when its physical forcing has a residual decomposition in the actual source ranges,

\[
F=Ar_a+I_{\rm phys}r_s,
\qquad r_a\in X_\sigma,\quad r_s\in\mathscr Y_\sigma,
\tag{8}
\]

with the required finite norms. Necessity is (4). Conversely, given (8), set
\[
\eta=(H_\perp-z)^{-1}(1-C)\mathcal I r_s,
\quad V=Uu+\eta,
\quad f=PV,
\quad \xi=A^*u+r_a.
\]
The exact lifted equation is
\[
(\mathbb K_\chi-z)V=A_\chi\xi+\mathcal I r_s.
\]
Its fast block is gapped, so it recovers precisely the completion (2); its synthesis is \(U^*V=u\). All source constraints and the original nonzero residual incidence hold. The quantitative maps give
\[
N_{\rm g}\le C\bigl(\|u\|_{\mathcal D_{4,-1}}
+\|r_a\|_{X_\sigma}+\|r_s\|_{\mathscr Y_\sigma}\bigr).
\]

This is an actual range criterion. No right inverse of \((A,I_{\rm phys})\), no inverse of \(PCP\), and no uniform lower bound for a source Gram has been established or assumed. Mere membership of \(F\) in \(\mathcal Y_{4,\sigma}\) does not by itself furnish a decomposition (8) preserving the exact same physical field.

## Independent old coordinate

The preceding constructions do not supply any old child pencil coordinate. For each such coordinate the unchanged relation remains
\[
U_j=u_{{\rm old},j}+v_{{\rm f},j},\qquad
r_{{\rm old},j}=\beta_j-C_j^*U_j,
\qquad (L_j-z)U_j=C_jr_{{\rm old},j}.
\]
Its positive mixed norm is the actual quotient norm in [positive old residual fine range](su4-positive-old-residual-fine-range.md), equation (2). In particular it retains the complete proper/probe fiber and both original outer momentum caps. Choosing \(\xi_0\) in (6) neither determines this residual nor makes the old/global difference vanish. Zero old data are a separate allowed choice only with that resulting difference still present; there is no additional identity \(\beta_j=q_j^\sharp\xi\) to impose without proof.

## Literal extraction test

Let \(J_c\) be one original normalized full-child physical section on a padded \(22\) chart, including its exact coordinate, density, Clifford and compact normal factors. Let \(\zeta\) be an admitted larger scalar padding for that chart. Define
\[
a_c=J_c^*\zeta u,\qquad
g_c=(1-J_cJ_c^*)\zeta u,\qquad
K_c=h_1+h_2+T_Y,
\]
\[
\Delta_c=J_c^*H_4J_c-K_c,
\qquad \mathcal M_c=(1-J_cJ_c^*)H_4J_c.
\]
The exact localized equation is

\[
(K_c-z)a_c
=J_c^*\zeta F-\Delta_ca_c-\mathcal M_c^*g_c
+J_c^*[H_4,\zeta]u.
\tag{9}
\]

The estimates used here are for this actual physical extraction, not arbitrary independent product data. The [coupled fast source gain](su4-coupled-fast-source-gain.md), equations (11)–(12), explicitly includes full \(31\), \(22\), \(211\) and regular rows and proves
\[
\|g_c\|_{\mathscr V_0^{\rm f}}\le CN,
\qquad \mathcal M_c^*:\mathscr V_0^{\rm f}\to\mathcal Y_{c,1}.
\]
For the bulk form, write the exact charge blocks as \(J_c^*Q_4J_c=S_c+\delta_c\) and \(B_c=(1-J_cJ_c^*)Q_4J_c\). The [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md), equation (2), and its complementary charge bounds give, on an outer annulus of radius \(R\), \(\delta_c=O(R^{-5/2})\) and \(B_c=O(R^{-1})\) from the complete child form to Hilbert space. Thus the exact identity
\[
\Delta_c=S_c^*\delta_c+\delta_c^*S_c+\delta_c^*\delta_c+B_c^*B_c
\]
has form size \(O(R^{-2})\), including the last term. This is the Hamiltonian argument written in [global fine frame deficit](su4-global-fine-frame-deficit.md), equation (7), applied to the actual complete \(22\) child. With the original upper cone and its padding retained, it gives

\[
\|a_c\|_{\mathcal V_{c,-1}}
+\|\Delta_ca_c\|_{\mathcal Y_{c,1}}
+\|\mathcal M_c^*g_c\|_{\mathcal Y_{c,1}}
\le CN.
\tag{10}
\]

Use a sequence of actual product-form tests \(w_R\) satisfying all of the following physical conditions: their complete section kernels and charge supports lie in \(\{\zeta=1\}\); their physical and product total radii are comparable to \(R\); and
\[
\|w_R\|_{\mathcal V_{c,0}}+\|J_cw_R\|_{\mathcal D_{4,0}}\le C.
\]
The plateau is that of the larger padding \(\zeta\), not of an individual squared-partition sibling. In particular,
\[
\|w_R\|_{\mathcal V_{c,-1}}\le CR^{-1},
\qquad \|J_cw_R\|_{\mathcal D_{4,-\sigma}}\le CR^{-\sigma}.
\]
Reflection of the entire current in (9) now makes its last pairing exactly zero, since \([H_4,\zeta]J_cw_R=0\). Equations (4), (9)–(10) prove the quantitative global test

\[
\boxed{
\bigl|\langle (K_c-z)a_c,w_R\rangle\bigr|
\le C(R^{-\sigma}+R^{-1})N.
}
\tag{11}
\]

No ordinary derivative of the unknown child field was inserted. Original fast and potential gates stay in their actual places; the test's complete kernel must lie on their admitted plateau for the vanishing current assertion. Otherwise their exact pairing must be retained in (11), and this particular lower bound is not automatic.

## Cost of the batch-106 leading source

For the actual product family of [continuous current row obstruction](su4-continuous-current-row-obstruction.md), take its supported leading test
\[
w_R=(T_1\otimes T_2)U_Rq_0,
\qquad q_0=(p\cdot D_y-i)q.
\]
Its child section kernels are compact and its outer support is \(m\asymp R\). The accepted full form bounds give the test norms required above. Its actual product source satisfies
\[
\langle (K_c-z_R)a_R,w_R\rangle\longrightarrow\|q_0\|^2>0.
\]
If a literal global extraction \(a_c\) agrees with this family in that pairing, up to \(o(1)\), and the complete test has the physical plateau placement stated above, then (11) forces

\[
\boxed{
N_R\ge cR^\sigma.
}
\tag{12}
\]

The same conclusion holds after any correction whose paired complete product residual is \(o(1)\). This is the useful matching condition for a separately constructed physical upper-cone cutoff or coherent chart realization; the present note does not assert such a realization without verifying that condition.

The companion [upper-cone current admission](su4-upper-cone-current-admission.md) verifies this placement using the admitted larger scalar chart padding and a literal upper-cone recut. It retains the complete residual error and the unchanged capped current. That padding is distinct from an individual physical partition or potential-gate amplitude.

The rescaling used to strengthen the raw-row obstruction multiplies the family by \(R^{-(1-t)}\), \(1/2<t<1\). Its source pairing is then of order \(R^{t-1}\). The corresponding global cost is

\[
\boxed{
N_R\ge cR^{\sigma+t-1}\longrightarrow\infty,
\qquad \sigma>\tfrac12,\quad t>\tfrac12.
}
\tag{13}
\]

Thus strong convergence to zero in the two raw product-row norms does not yield a bounded family in the original globally admitted norm. The conclusion uses the literal physical extraction and the correlated positive forcing, rather than the formal choice of source coordinates. It preserves all source metrics, original point and continuous branches, independent old residuals and opposite-current companions. It does not prove the missing regular current bound for arbitrary globally admitted families; it excludes importing this specific raw-row counterfamily at bounded global cost under the verified test placement.
