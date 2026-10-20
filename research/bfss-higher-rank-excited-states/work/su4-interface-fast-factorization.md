# SU(4) interface fast factorization

Date: 2026-10-20. Batch: 063. Status: an exact local unitary incidence rotation, a fast Feshbach factorization, and an explicit dressed form congruence retaining the whole coarse child Hamiltonian. The normalized comparable geometry has a \(5/2\)-gain form comparison after fixed energy factors. An unmatched retained source amplitude stays explicit in the factorization; no global unfiltered source normalization is used. A selected inverse of the resulting covariant massive model is a separate input. The unit [entry](../ENTRY.md) was read in full. The deduction awaits independent review.

## Physical form and local rotation

Use the actual interface operator in [comparable interface source](su4-comparable-interface-source.md), equations (37)–(40):

$$
L_{\rm int}
=
\begin{pmatrix}L_c&0\\0&L_f\end{pmatrix}
+\mathcal K\mathcal K^*,
\qquad
\mathcal K=
\binom{-C_3s}{C_fc}.
\tag{1}
$$

Here \(L_c=H_3+T_y\), \(L_f=H_2+T_{x,y}\), \(C_3\) is the full actual child source, and \(C_f\) is the selected positive-leaf source extended by zero on unused source coordinates. On one admitted leaf \(C_f=\sqrt\gamma\,\iota_e\), with the complete eigenspace \(\mathscr E_e\) and its center and Clifford factors. Write \(c=w_3\), \(s=w_f\), with \(c^2+s^2=1\). On unused source rows \(s=0\); their complete child operator is not removed.

All local identities below are realized on a padded comparable collar, with the original physical localization placed inside its plateau. Let

$$
U:\mathscr H_f\longrightarrow\mathscr H_c,\qquad
U^*U=1,\qquad P=UU^*,\qquad Q=1-P
\tag{2}
$$

be the actual normalized fast section on that collar. Its domain contains the entire retained SU(2) child, before any positive-leaf restriction. Thus \(Q\) removes only the genuine fast vacuum. It is not the complement of \(\mathscr E_e\).

The actual Gaussian and charge product-rule estimates give bounded maps

$$
U:\mathcal V_f\to\mathcal V_c,\qquad
U^*:\mathcal V_c\to\mathcal V_f,\qquad
P,Q:\mathcal V_c\to\mathcal V_c,
\tag{3}
$$

where \(\mathcal V_i=D((L_i+1)^{1/2})\), with the local Dirichlet convention on the larger collar. The common-center \(c,s\) and their adjoints preserve \(\mathcal V_f\). Their physical lifts are the ones constant along the chosen fast fibers; raw child-radius cutoffs remain separate source discrepancies.

Define

$$
\boxed{
\mathcal R=
\begin{pmatrix}
Q+UcU^*&-Us\\
sU^*&c
\end{pmatrix}.
}
\tag{4}
$$

In the orthogonal coordinates
\[
\mathscr H_c\oplus\mathscr H_f
=Q\mathscr H_c\oplus\mathscr H_f\oplus\mathscr H_f
\]
it is \(1_Q\oplus r\), where

$$
r=\begin{pmatrix}c&-s\\s&c\end{pmatrix}.
\tag{5}
$$

Consequently \(\mathcal R^*\mathcal R=\mathcal R\mathcal R^*=1\) exactly. Equation (3) proves that both \(\mathcal R\) and \(\mathcal R^*\) preserve the complete physical form space. Pulling back \(L_{\rm int}\) therefore gives its actual closed form and its associated self-adjoint operator. No invariance of an independently chosen second-order operator domain is needed.

The genuine fast vector \(q\in Q\mathscr H_c\) is fixed by (4). Every slow covector, residual child gauge constraint, fast charge and cross Gram remains in this form realization. The local assertion \(U^*U=1\) is used only on the padded source where its profiles have been normalized; it is not assigned to the original globally cut source map.

## Exact source defect

The source and physical center multipliers are identified in the displayed order. Since \(C_f\) acts only on the positive leaf, its scalar center weights commute with it. Put

$$
\delta=C_3s-UsC_f,\qquad
d=Q\delta,\qquad a=U^*\delta.
\tag{6}
$$

This definition retains the original physical profile and cutoff discrepancy. It also retains every cross entry involving the selected part of the full \(C_3\). In the \(Q\oplus f\oplus f\) coordinates, the actual column is

$$
\mathcal K=\begin{pmatrix}-d\\-sC_f-a\\cC_f\end{pmatrix}.
\tag{7}
$$

Direct application of (4) gives

$$
\boxed{
\mathcal R^*\mathcal K
=\begin{pmatrix}
-d\\
-ca\\
C_f+sa
\end{pmatrix}.
}
\tag{8}
$$

In particular the ideal column \((-UsC_f,cC_f)\) rotates exactly to \((0,C_f)\). A nonzero \(a\) does not vanish merely because the coherent Gram is close to one. Its place in (8) is explicit.

Rotating the kinetic form before eliminating its fast coupling is legitimate, but does not make that coupling a \(5/2\)-gain error. The following factorization performs the elimination first.

## Asymmetric fast factorization

On the larger padded collar write the exact form blocks of \(L_c-z\), in \(Q\oplus f\) order, as

$$
L_c-z=
\begin{pmatrix}
D(z)&B\\
B^*&A(z)
\end{pmatrix},
\quad
D(z)=Q(L_c-z)Q,\quad
B=QL_cU.
\tag{9}
$$

The actual fast gap gives \(D(z)^{-1}=R_Q(z)\), with its retained radial-locality bounds, and \(D(z)\ge cR-z\) in the form sense. Put

$$
V(z)=-R_Q(z)B,\qquad
U_d(z)=U+V(z),\qquad
\mathcal T(z)=
\begin{pmatrix}
1&V(z)&0\\
0&1&0\\
0&0&1
\end{pmatrix}.
\tag{10}
$$

The admitted estimates are

$$
\|Vf\|\le CR^{-3/2}\|f\|_{\mathcal V_f},
\qquad
\|Vf\|_{\mathcal V_c}\le CR^{-1}\|f\|_{\mathcal V_f}.
\tag{11}
$$

Thus \(\mathcal T(z)\) and its triangular inverse are bounded on the full form spaces. They are not claimed to be unitary.

Exact form multiplication gives

$$
\boxed{
\mathcal T(\bar z)^*
(L_{\rm diag}-z)\mathcal T(z)
=
\operatorname{diag}\bigl(D(z),S(z),L_f-z\bigr),
}
\tag{12}
$$

where

$$
S(z)=A(z)-B^*R_Q(z)B.
\tag{13}
$$

The actual asymmetric identity is

$$
(L_c-z)U_d(z)=U(L_f-z)+F_c(z).
\tag{14}
$$

Multiplying (14) by \(U^*\), and using \(U^*V=0\), yields

$$
\boxed{
S(z)=L_f-z+E_c(z),\qquad E_c(z)=U^*F_c(z).
}
\tag{15}
$$

The matched source \(F_c\), hence \(E_c\), has the admitted \(5/2\) form gain on the comparable collar. Any raw conic source \(U[L_f,\chi]\) must already be matched or retained separately; it is not included in this gain by notation. Equations (12)–(15) use the asymmetric identity itself, not the false replacement \(L_cU-U L_f=O(R^{-5/2})\).

The dressed retained Gram is also exact:

$$
U_d(\bar z)^*U_d(z)=1+V(\bar z)^*V(z).
\tag{16}
$$

After fixed fine energy factors its discrepancy has gain three by (11). The analogous two-column Gram is
\[
r^*\operatorname{diag}(1+V(\bar z)^*V(z),1)r.
\]
There is no unfiltered inversion or deletion of this Gram.

## Fast penalty and complete source metric

The source under the same triangular transformation is

$$
\mathcal T(\bar z)^*\mathcal K
=\begin{pmatrix}-d\\-sC_f-a_z\\cC_f\end{pmatrix},
\qquad
a_z=a+V(\bar z)^*d.
\tag{17}
$$

Define its retained two-component column by

$$
h_z=\binom{-sC_f-a_z}{cC_f}.
\tag{18}
$$

The fast diagonal block of the transformed interface is \(D(z)+dd^*\). It keeps its gap because \(dd^*\ge0\) at real parameter. Its inverse exists in the same bounded window for a sufficiently distant collar. Eliminating this full block gives the exact retained Schur form

$$
\boxed{
\mathscr S_{\rm int}(z)
=
\begin{pmatrix}L_f-z+E_c(z)&0\\0&L_f-z\end{pmatrix}
+h_z\,M_d(z)^{-1}h_{\bar z}^*,
\qquad
M_d(z)=1+d^*R_Q(z)d.
}
\tag{19}
$$

Indeed
\[
1-d^*(D+dd^*)^{-1}d=(1+d^*D^{-1}d)^{-1}.
\]
This is the usual bounded source identity in the closed fast form realization. It is a gap estimate, not an inverse of a child threshold block.

The source metric \(M_d(z)\) retains every actual fast cross Gram. In particular \(d\) need not be finite rank, and \(d^*R_Qd\) is not diagonalized in the child source labels. Formula (19), together with the triangular reconstruction, is an exact factorization of the actual interface on the local physical form domain.

## Covariant massive model

Apply \(r\) only after (19). Its actual transformed column is

$$
\ell_z=r^*h_z=\binom{-ca_z}{C_f+sa_z},
\qquad
\ell_0=\binom{0}{C_f}.
\tag{20}
$$

Therefore

$$
\boxed{
r^*\mathscr S_{\rm int}(z)r
=\mathscr L_\theta-z+\mathcal E(z),
}
\tag{21}
$$

where

$$
\begin{aligned}
\mathscr L_\theta
&=r^*\operatorname{diag}(L_f,L_f)r+\ell_0\ell_0^*,
\\
\mathcal E(z)
&=r^*\operatorname{diag}(E_c(z),0)r
+\ell_zM_d(z)^{-1}\ell_{\bar z}^*
-\ell_0\ell_0^*.
\end{aligned}
\tag{22}
$$

Both lines are exact. If \(c=\cos\theta\), \(s=\sin\theta\), then the common center kinetic form gives

$$
\boxed{
\mathscr L_\theta
=H_2+
\begin{pmatrix}
T_C+v_\theta&D_\theta\\
-D_\theta&T_C+v_\theta+C_fC_f^*
\end{pmatrix},
\quad
v_\theta=\frac12|\nabla_C\theta|^2,\quad
D_\theta=\nabla_C\theta\cdot\nabla_C+\frac12\Delta_C\theta.
}
\tag{23}
$$

Here \(D_\theta^*=-D_\theta\). The scalar \(v_\theta\), of order \(R^{-2}\), is part of the principal covariant kinetic form. It is not an error. On the selected positive leaf, \(H_2=e\) and \(C_fC_f^*=\gamma\). On the complete retained space the other child components remain in (23); they are not assigned the fast gap from (9).

## Size after fixed energy factors

For the normalized comparable geometric source, the actual shear and odd-fast calculation in [inherited return source](su4-inherited-return-source.md), equations (24)–(31), gives the following concrete normalization. Retain its genuine unitary mean-center half-density transport and its actual phase in the fine identification. Their commutators with the fine Hamiltonian have form gain three on the positive finite leaf. The transformed source then obeys, with fixed smooth fine energy factors and their reflected adjoints,

$$
d:\mathcal V_{f,a}\to L^2_{a+3/2},
\qquad
a:\mathcal V_{f,a}\to L^2_{a+3}.
\tag{24}
$$

The second statement concerns the retained normalized geometric discrepancy. It is stronger than the coherent Gram identity alone: it uses the actual unitary mean/phase transport. A real order-two scalar amplitude from the original physical cutoffs is excluded from (24) and kept separately below. The finite leaf differential and polynomial factors are bounded by its Schwartz property. Both center spectators require only their fixed energy graph.

Together with (11), equation (24) gives \(a_z\) gain three in the reflected retained form pairing when its source is energy localized. The fast source metric has the exact identity

$$
M_d^{-1}-1=-d^*(D+dd^*)^{-1}d.
\tag{25}
$$

With energy factors at both source endpoints, its Hilbert gain is four: the two \(d\) factors contribute \(3/2+3/2\), and the fast inverse contributes one. With a fixed factor at only one endpoint, boundedness of the other \(d\) still gives gain \(5/2\). These one-sided bounds retain the actual source metric when energy factors do not commute with it.

Expanding the last line of (22) with \(\ell_z=\ell_0+\varepsilon_z\), \(\varepsilon_z=(-ca_z,sa_z)^T\), and using (25) proves

$$
\boxed{
\boldsymbol F\,\mathcal E(z)\,\boldsymbol F:
\mathcal V_{f,a}^{\oplus2}
\longrightarrow
(\mathcal V_f^{\oplus2})^*_{a+5/2},
\qquad
\boldsymbol F=\operatorname{diag}(F(L_f),F(L_f)).
}
\tag{26}
$$

The notation denotes the usual reflected weighted form gain; annular norms are \(O(R^{-5/2})\). The term \(E_c\) is the limiting rate. The energy factors remain in their displayed slots. In particular a commutation of \(F\) through \(c,s\), \(M_d^{-1}\), or the nonlocal dressing is not required.

For every \(2<\nu<5/2\), (26), local ellipticity and the finite positive leaf give a compact source comparison with gain \(\nu\). Equivalently, on a two-sided weighted form realization with \(2s<5/2\), its exterior compactness margin is \(5/2-2s\). This is the local compact factorization needed before applying a selected inverse for the covariant model. It is not itself that inverse.

## Unmatched amplitude

If the actual source still has
\[
\delta=\delta_{\rm geom}+\Delta_{\rm amp}
\]
with \(U^*\Delta_{\rm amp}\) only of order two, its contribution remains in \(a_z\), \(\ell_z\), and the exact second line of (22). It cannot be included in (26). The exact physical partition cancellation in [filtered coherent Gram](su4-filtered-coherent-gram.md), equations (19)–(23), removes this linear amplitude only when its stated physical partition identity holds.

Otherwise the interface retains this source term, or it is handled through the undifferentiated source-discrepancy return identity. Its compactness criterion \(s+t<2\), with the regular-reference response at weight \(t\), is separate from the \(5/2\) differential source comparison. The rotation does not differentiate \(\Delta_{\rm amp}\), assign it an improved weight, or erase a child-continuum coupling.

## Whole child principal without cutoff gluing

The comparison with the complete coarse product can be written directly, without introducing a globally gapped complement to an exterior section. Put \(b=c-1\), and define

$$
\boxed{
\mathcal W(z)=
\begin{pmatrix}
1+U_d(z)bU^*&-U_d(z)s\\
sU^*&c
\end{pmatrix},
\qquad
\mathcal W(z)^{-1}=
\begin{pmatrix}
1+U_d(z)bU^*&U_d(z)s\\
-sU^*&c
\end{pmatrix}.
}
\tag{27}
$$

The inverse follows solely from \(U^*U_d=1\), \(c^2+s^2=1\), and \(U^*V=0\). A global transformation for the original incidence weights requires these section identities and the physical form bounds on the entire supports of \(b=c-1\) and \(s\), including the whole original fine plateau \(s=1,c=0\), with compatible frames and tails. Bounds on a padded comparison collar alone do not establish that extension. If the required extension is available in a refined cone \(|x|\ge c_0|y|\), with \(c_0>0\), then the child radius is comparable with the full product radius wherever these multipliers feed a child source, and (3) and (11) give form preservation there. Only \(v_\theta,D_\theta\) are supported in the narrower transition where the original angle varies. With only the established padded collar section, (27)–(32) are local reflected-form identities on their admitted support. Displaying the full \(L_c\) block does not by itself make this a global operator transformation. No change of the original weights or removal of the original fine plateau is made here.

In the local \(Q\oplus f\oplus f\) coordinates, (27) is precisely
\[
\mathcal T(z)(1_Q\oplus r)\mathcal T(z)^{-1}
=
\begin{pmatrix}
1&V(z)(c-1)&-V(z)s\\
0&c&-s\\
0&s&c
\end{pmatrix}.
\]
Under the whole-support section premise above, this formula also describes its extension by the identity. A deep input where \(c=1,s=0\) is unchanged. Fast outputs of \(V\) still have their admitted radial tails; no compact output support is asserted.

Write \(H=L_c-z\), \(h=L_f-z\), \(F=F_c(z)\), and \(F^\sharp=F_c(\bar z)^*\). The asymmetric identities give
\[
HU_d=Uh+F,\qquad
U_d(\bar z)^*H=hU^*+F^\sharp,\qquad
U_d(\bar z)^*HU_d=h+U_d(\bar z)^*F.
\]
Expanding (27) therefore proves the exact closed-form identity

$$
\boxed{
\mathcal W(\bar z)^*
\begin{pmatrix}L_c-z&0\\0&L_f-z\end{pmatrix}
\mathcal W(z)
=
\begin{pmatrix}
L_c-z+Uv_\theta U^*&UD_\theta\\
-D_\theta U^*&L_f-z+v_\theta
\end{pmatrix}
+\mathcal E_F(z),
}
\tag{28}
$$

where

$$
\begin{aligned}
(\mathcal E_F)_{11}
&=FbU^*+UbF^\sharp
+UbU_d(\bar z)^*FbU^*,\\
(\mathcal E_F)_{12}
&=-Fs-UbU_d(\bar z)^*Fs,\\
(\mathcal E_F)_{22}
&=sU_d(\bar z)^*Fs,\\
(\mathcal E_F)_{21}(z)
&=(\mathcal E_F)_{12}(\bar z)^*.
\end{aligned}
\tag{29}
$$

For example the leading correction in the first block is
\[
U(hb+bh+bhb+shs)U^*
=U(chc+shs-h)U^*=Uv_\theta U^*.
\]
Both placements of each derivative have been retained. The off-diagonal leading expression is
\[
U(-chs+shc)=UD_\theta.
\]
Thus the complete \(L_c=H_3+T_y\) remains literally in the upper-left block of (28). There is no assembly of separate Dirichlet inverses and no new raw cutoff commutator.

For the ideal matched source \(\mathcal K_0=(-UsC_f,cC_f)^T\),

$$
\boxed{\mathcal W(\bar z)^*\mathcal K_0=\binom{0}{C_f}.}
\tag{30}
$$

Consequently its principal operator is

$$
\boxed{
\mathbb P_\theta=
\begin{pmatrix}
L_c+Uv_\theta U^*&UD_\theta\\
-D_\theta U^*&L_f+v_\theta+C_fC_f^*
\end{pmatrix}.
}
\tag{31}
$$

Every entry of \(\mathcal E_F\) in (29) contains the actual matched \(F_c\) and form-bounded factors. On the comparable source support it therefore has the \(5/2\) form gain after the fixed energy factors, with the original reflected and radial-locality bounds. This proves the local complete-child comparison directly from the asymmetric dressed identity. Its global realization for the original \(\mathcal L_{\mathrm{int}}\) still requires the whole-support extension stated after (27).

For the original source \(\mathcal K=\mathcal K_0+(-\delta,0)^T\), the additional transformed column is exactly

$$
\boxed{
\mathcal W(\bar z)^*\binom{-\delta}{0}
=
\binom{-\delta-UbU_d(\bar z)^*\delta}
{sU_d(\bar z)^*\delta}.
}
\tag{32}
$$

Its cross products with \((0,C_f)^T\) and its square remain in the transformed penalty. Equations (19)–(26) give the fast elimination and quantitative treatment for its normalized geometric part; an unmatched order-two amplitude is retained as stated above. No source discrepancy is differentiated in (32).

The positive \(Uv_\theta U^*\) in (31) and the massive lower block identify the candidate principal for a global selected-inverse construction, subject to the whole-support extension. Their invertibility is not implied by (28). In particular, the actual parent coarse/fine source overlap can restrict the incidence transition to a small interval of \(|x|/|y|\), forcing a large angular derivative of \(\theta\). The child section may extend farther than that source overlap; this does not authorize replacing the original incidence weights by a freely chosen gentle transition. A small Birman–Schwinger constant based on such a transition requires a separate source-preserving construction. Replacing a \(y^{-1}\) product-resolvent bound by an \(x^{-1}\) bound would also require an actual child-channel estimate.

Thus the local identities (27)–(32) display the full child operator while identifying the complete covariant principal and its genuine comparable form error. The whole-support section extension, the global selected inverse, and any unmatched source amplitude remain explicit remaining inputs.
