# SU(4) filtered coherent Gram

Date: 2026-10-20. Batch: 062. Status: a three-power coherent Gram estimate on a comparable positive-leaf collar, derived from the actual overlap kernel and the exact local isometry identity. The estimate is a form-graph statement before a fixed fine-energy factor. Original physical cutoff amplitudes require the partition identity stated below; an individual amplitude error of order two is not absorbed into a normalized section. The unit [entry](../ENTRY.md) was read in full. The new deduction awaits independent review.

## Local source

Fix a complete positive eigenspace \(\mathscr E_e=\ker(H_2-e)\), \(e>0\). On one padded comparable \(211\) collar the fine source is

$$
\mathscr F=\mathscr E_e\widehat\otimes L^2(\mathbb R^{18}_C),
\qquad
K_f=e+T_C,
\qquad
\mathcal V_f=D((K_f+1)^{1/2}).
\tag{1}
$$

Only the finite positive leaf is Schwartz. Both center variables remain arbitrary. A coarse spectator is compared with this source through its actual scalar fast section; no Schwartz property is assigned to that spectator.

Let \(I_0,I_1,\ldots,I_n\) be the actual padded direct and nested positive-leaf sections on this collar. Each contains its normalized compact fast profile, exact density and Clifford transport. Normalize the finite leaf cutoff by its finite Gram as in [inherited return source](su4-inherited-return-source.md), equation (6). Choose the comparison collar strictly inside the physical output plateaux. These local sections are isometries on their common source:

$$
I_j^*I_j=1.
\tag{2}
$$

Equation (2) is local. It is not the Gram identity for an original cut source on its unrestricted Hilbert space. Scalar incidence weights are placed separately below; there is no division by a weight where it vanishes.

Choose real common-center functions \(w_j\), with

$$
p_j=w_j^2,\qquad
\sum_jp_j=1,\qquad
|\partial_C^\alpha p_j|\le C_\alpha R^{-|\alpha|}
\tag{3}
$$

on the radius-\(R\) collar. Every section is defined on a larger collar than the support where it is used. Set

$$
I_{\rm coh}=\sum_jI_jp_j,\qquad
G=I_{\rm coh}^*I_{\rm coh}.
\tag{4}
$$

The claim is

$$
\boxed{
G-1:\mathcal V_{f,a}\longrightarrow\mathcal V_{f,a+3}^*,
\qquad
F(K_f)(G-1)F(K_f):X_a\longrightarrow X_{a+3},
}
\tag{5}
$$

with the usual reflected interpretation of weighted form spaces. Here \(F\) is any fixed smooth compact energy factor, \(X_a=L_a^2\), and only the finite available weights are asserted. Equivalently the localized annular norm in the indicated graphs is \(O(R^{-3})\). The right member of (5) compares the filtered Gram with \(F(K_f)^2\), not with the identity on the full Hilbert space.

## Actual overlap kernel

Use the actual common-normal coordinate change from [inherited return source](su4-inherited-return-source.md), equations (24)–(29). Write its complete fine fast coordinate as \(Z\in\mathbb R^{80}\), and the retained leaf coordinate as \(B\). Its center shift satisfies

$$
C'=C+\delta C_j(C,B,Z),\qquad
|\delta C_j|\le C|Z|^2/R,\qquad
|D_C\delta C_j|\le C|Z|^2/R^2.
\tag{6}
$$

Fixed-width fast cutoffs and strict cone margins are retained. For \(R\) large, \(C\mapsto C'\) at fixed \(B,Z\) has uniformly bounded Jacobian and inverse Jacobian on the padded collar.

After contracting the leaf and fast variables, the exact cross operator has the form

$$
(I_0^*I_jf)(C)
=\int M_j(C,B,Z)\,
f(C+\delta C_j(C,B,Z))\,dB\,dZ.
\tag{7}
$$

The matrix \(M_j\) contains both leaf profiles, both fast profiles, the exact coordinate half density, the finite Clifford transport and the finite leaf Gram normalization. It is not replaced by its Gaussian expectation. The uniform external frequency gap, the actual finite-width change of coordinates and the finite leaf Schwartz bounds imply, on an annulus and for a sufficiently large fixed \(N\),

$$
\|M_j(C,B,Z)\|
\le C_N R^{40}\exp(-cR|Z|^2)\langle B\rangle^{-N}.
\tag{8}
$$

The same bound, with changed constants, holds after using the inverse coordinate change. The power \(40\) is half of the eighty-dimensional fast real dimension. Fixed polynomial factors from the coordinate density are harmless on the fixed-width collar. In particular,

$$
\int R^{40}e^{-cR|Z|^2}|Z|^2\,dZ
\le CR^{-1}.
\tag{9}
$$

For a common-center multiplier \(p\) satisfying (3), the exact commutator kernel is

$$
([I_0^*I_j,p]f)(C)
=\int M_j(C,B,Z)
\bigl[p(C+\delta C_j)-p(C)\bigr]
f(C+\delta C_j)\,dB\,dZ.
\tag{10}
$$

The mean-value theorem is applied only to the known smooth multiplier:

$$
|p(C+\delta C_j)-p(C)|
\le C|Z|^2/R^2.
\tag{11}
$$

For each \(B,Z\), change \(C\) to \(C'\) in the \(L^2\) norm. Its Jacobian is uniformly bounded. Minkowski's inequality, (8), and (9) then prove

$$
\boxed{
\|[I_0^*I_j,p]\|_{L^2\to L^2}
\le CR^{-3}.
}
\tag{12}
$$

Fixed polynomial center weights may be inserted on either side because \(\langle C'\rangle\asymp\langle C\rangle\) on this support. Thus (12) has the stated weighted versions. This is a direct weighted Schur estimate for the actual pullback kernel. It does not Taylor-expand \(f\), assume a bounded center momentum, or replace the exact shear by its mean.

The mean center transport and the finite base phase are both included in (7). Multiplicative phases commute with the scalar \(p\); the displacement of \(p\) is still precisely the quantity in (11). No commutator with \(H_2\), or with a leaf coordinate-square multiplier, enters (12).

## Coherent Gram identity

Put

$$
W_j=I_j-I_0,\qquad
a_j=I_0^*W_j,\qquad
E=\sum_jW_jp_j.
\tag{13}
$$

The existing actual section comparison gives, on the positive-leaf graph,

$$
\|W_jf\|\le CR^{-3/2}\|f\|_{\mathcal V_f}.
\tag{14}
$$

The unrestricted center shear in (6) is the reason that (14) is not stated as an unfiltered Hilbert-operator bound. A fixed \(F(K_f)\) supplies all needed finite center derivatives. Multiplication by \(p_j\) preserves \(\mathcal V_f\) uniformly; no commutation of \(p_j\) with \(F(K_f)\) is used.

The exact isometry identity (2) gives

$$
a_j+a_j^*=-W_j^*W_j.
\tag{15}
$$

Since \(I_{\rm coh}=I_0+E\), there is consequently the exact algebraic formula

$$
\boxed{
G-1
=\sum_j[a_j,p_j]
-\sum_jp_jW_j^*W_j
+E^*E.
}
\tag{16}
$$

The first sum has the \(R^{-3}\) Hilbert bound (12), since
\([a_j,p_j]=[I_0^*I_j,p_j]\). Every other term is quadratic in the graph-small differences (14). For example,

$$
|\langle f,p_jW_j^*W_jg\rangle|
=|\langle W_jp_jf,W_jg\rangle|
\le CR^{-3}\|f\|_{\mathcal V_f}\|g\|_{\mathcal V_f}.
\tag{17}
$$

This proves the annular graph form estimate and then (5), by the fixed energy calculus and a padded dyadic partition. Local compactness after the energy factors is ordinary finite-dimensional-leaf Rellich compactness in the eighteen center variables. For every fixed \(\nu<3\), the map from \(X_a\) to \(X_{a+\nu}\) is compact: its exterior norm is \(O(R^{\nu-3})\). Thus any \(2<\nu<3\) supplies a compact error above the required two-power threshold. Compactness at the saturated gain-three endpoint is not asserted.

In particular the possible order-two mean center shear contributes through the skew part of \(a_j\). Its symmetric part is fixed by (15), and its remaining commutator with \(p_j\) gains the additional inverse radius in (12). There is no surviving order-two term in this normalized coherent Gram.

## Original scalar amplitude

An original physical scalar cutoff must not be silently included in \(I_j\) while retaining (2). Let \(\Theta_j\) be the original physical path multipliers, and let \(w_j^0\) denote \(w_j(C)\) pulled back by the direct reference coordinates. Thus

$$
w_j^0I_0=I_0w_j.
\tag{18}
$$

Suppose the actual path partition on the physical collar satisfies

$$
\sum_j\Theta_j^2=1,\qquad
\sum_j(w_j^0)^2=1.
\tag{19}
$$

Inactive paths may be omitted only with their established Schwartz or remote-fast tails retained. Define

$$
\delta_j=\Theta_j-w_j^0,\qquad
A_{\rm act}=\sum_j\Theta_jI_jw_j.
\tag{20}
$$

The exact scalar partition gives

$$
\sum_j\delta_jw_j^0
=-\frac12\sum_j\delta_j^2.
\tag{21}
$$

Consequently the exact difference from (4) is

$$
\boxed{
A_{\rm act}-I_{\rm coh}
=\sum_j\delta_jW_jw_j
+\sum_j(w_j^0I_j-I_jw_j)w_j
-\frac12\sum_j\delta_j^2I_0.
}
\tag{22}
$$

This keeps both scalar weight placements. The original coarse-radius replacement has a leaf-dependent term of size \(R^{-2}\) on a finite positive leaf. Its leading amplitude is among the \(\delta_j\); equation (21) cancels its linear coherent contribution. The remaining estimates are:

* The first term of (22) has size \(R^{-7/2}\) on the fixed fine-energy graph, using the finite leaf Schwartz bounds in the coefficient-weighted version of (14).
* The second term has size \(R^{-3}\), by the uncontracted version of (10)–(11). Here the \(L^2\) Gaussian fourth moment bounds multiplication by \(|Z|^2/R^2\).
* The last term has size \(R^{-4}\), again on the positive finite leaf.

Thus \(A_{\rm act}-I_{\rm coh}\) has gain three on this graph. The second term has fast form gain \(5/2\): its transverse quadratic factor may have both a vacuum component and an excited component, and a fast charge costs at most \(R^{1/2}\). Applying the Hamiltonian into the physical form dual therefore preserves the \(5/2\) source budget. Fixed leaf differential words in the other terms have their Schwartz bounds. This argument never commutes a leaf cutoff through \(H_2\) and never discards an order-two \([H_2,B^2]\) term separately.

If (19) has not been established for the actual physical path weights, the precise surviving expression is

$$
R_{\rm amp}
=\sum_j(\Theta_j-w_j^0)I_0w_j
=\frac12
\left(\sum_j\Theta_j^2-1-\sum_j\delta_j^2\right)I_0.
\tag{23}
$$

The first term on the right may have order two. Normalizing each cut profile independently does not remove it from the actual source or penalty. In that case the exact source discrepancy must be retained in the return, rather than assigning the normalized Gram theorem to the original source. Equations (19)–(23) give the concrete partition test needed for the source realization.

## Energy insertion and fast dressing

The source identity for a dressed column is asymmetric. If

$$
(H-z)D(z)=I(K_f-z)+F(z),
\qquad
F:\mathcal V_{f,a}\to\mathcal Y_{a+5/2},
\tag{24}
$$

then the exact resolvent identity is

$$
(H-z)^{-1}I-I(K_f-z)^{-1}
=(D(z)-I)(K_f-z)^{-1}
-(H-z)^{-1}F(z)(K_f-z)^{-1}.
\tag{25}
$$

The first term contains the genuine complementary dressing, ordinarily of Hilbert size \(R^{-3/2}\). A full-vector smooth energy insertion does not acquire gain \(5/2\) merely from (24). It must retain this dressing. Compression by \(I^*\) removes it when the exact fast orthogonality \(I^*(D-I)=0\) holds.

This paragraph applies to an admitted local fast column or to a column whose geometric interface has already been matched. An additional raw scalar-cutoff source \(I_0[K_f,\chi]\) remains separate; it is not assigned the \(5/2\) gain in (24) or used to justify (26).

This distinction does not prevent a three-power Gram estimate. Suppose \(\eta^2+\zeta^2=1\) is a smooth physical energy partition, \(\eta=1\) on a neighborhood of the fixed fine energy support, and the almost-analytic integration of (25) gives

$$
\|\zeta(H)IF(K_f)\|\le CR^{-3/2}.
\tag{26}
$$

The fast inverse and the \(5/2\) form source give (26) with polynomial nonreal-parameter losses absorbed by the almost-analytic extension. Then exactly

$$
\boxed{
F(K_f)\bigl(I^*\eta(H)^2I-1\bigr)F(K_f)
=-\bigl(\zeta(H)IF(K_f)\bigr)^*
\bigl(\zeta(H)IF(K_f)\bigr),
}
\tag{27}
$$

which has gain three. The \(R^{-3/2}\) spectral leakage is squared, not declared absent. For the full coherent cross Gram, use the actual kernel estimate and the source partition above; (27) alone controls only a diagonal entry.

All fine energy factors remain on the right of the fine source and on the left of its reflected adjoint. Deep \(31\) child dynamics, its selected low product inverse and its complete continuum are unchanged by this comparable-collar calculation.
