# SU(4) conic kernel weight

Date: 2026-10-20. Batch: 065. Status: a positive weighted gain for the actual complete-child Born comparison, and a corresponding improvement of every selected coupled source kernel at its fine opening. A conditional optical-first implication explains how this improvement removes the order-two source endpoint. The final global physical kernel identification is not asserted. The unit [entry](../ENTRY.md) was reread in full.

The inputs are the actual [Born comparison](su4-conic-born-comparison.md), [whole fine leaf extension](su4-whole-fine-leaf-extension.md), [low-child closed leaf](su4-low-child-closed-leaf.md), [asymmetric child inverse](su3-asymmetric-threshold-resolvent.md), and [coupled interface Fredholm family](su4-coupled-interface-fredholm.md). The original conic weights, complete child continuum, positive point projections, massive feedback, and source discrepancies remain present.

## Weighted comparison

Use the actual operators

$$
L=H_3+T_y,\qquad l=e+T_x+T_y,\qquad
r=\langle x,y\rangle,\quad r_x=\langle x\rangle,\quad
\rho=\langle X_3\rangle .
\tag{1}
$$

Let \(w=r^{-1}\psi_{\rm cone}\) be the padded multiplier in the coupled note. Its support has \(r_x\asymp r_y\), and its fixed inner cutoff agrees with the global cut section \(U\). Let

$$
B(z)=wU^*(L-z)^{-1}Uw,\qquad
B_f(z)=w(l-z)^{-1}w,\qquad
\mathscr F_b=\{f:r^bf\in L^2_{x,y}(\mathscr E_e\otimes\mathscr C)\}.
\tag{2}
$$

Then, for every fixed

$$
0<\varepsilon<\frac14,
\tag{3}
$$

the actual difference has the additional bounded map

$$
\boxed{
B^\pm(E)-B_f^\pm(E):
\mathscr F_0\longrightarrow\mathscr F_\varepsilon .
}
\tag{4}
$$

The bound is uniform on the fixed total-energy window, including the selected nonreal approach. Its ordinary-space compactness and norm continuity remain those already proved in the Born note. Equation (4) is a weighted bound; weighted norm continuity is not required below.

Keep the exact global identity and spectral decomposition of that note:

$$
(L-z)D=U(l-z)+F,\qquad U^*D=\chi^2,\qquad w\chi^2=w,
\qquad q=Q(1-\eta(H_3)^2).
\tag{5}
$$

Here \(\eta\) is supported below \(e/2\), and \(Q\) removes the finite actual positive child atoms in the relevant window. With \(R=(L-z)^{-1}\) and \(R_f=(l-z)^{-1}\),

$$
B-B_f
=wU^*(1-q)RUw
-wU^*(1-q)DR_fw
-wU^*qRF R_fw .
\tag{6}
$$

The proof of (4) treats these exact three terms separately.

## Closed and point part

Put \(T=\eta(H_3)U\). The low-child calculation gives

$$
T:L^2_b(x)\longrightarrow L^2_{b+3/2}(X_3)
\tag{7}
$$

for every fixed weight used here, with its weighted adjoint. All these operators commute with multiplication in the spectator \(y\).

The critical complete free-\(y\) estimate bounds
\[
Q_y(z)=r_y^{-1}(L-z)^{-1}r_y^{-1}
\]
on the full child product. The low part of the first term in (6) is exactly

$$
(r_yTw)^*Q_y(z)(r_yTw).
\tag{8}
$$

The right endpoint is bounded. For the left endpoint, \(T^*:L^2(X_3)\to L^2_{3/2}(x)\), while
\[
r^\varepsilon r_yw\,r_x^{-\varepsilon}
\]
is bounded on the cone. Hence \(r^\varepsilon(r_yTw)^*\) is bounded for \(\varepsilon\le3/2\). Equation (8) therefore has the gain (4). This argument retains the whole low child spectrum, including zero and its continuum.

For a positive child atom \(P_\mu\), let \(T_\mu=P_\mu U\). The extracted finite column \(U^*P_\mu\) has every fixed \(x\)-moment below \(5/2\). Thus the same endpoint argument, with
\[
r_y^{-1}(T_y+\mu-z)^{-1}r_y^{-1}
\]
between the two actual atomic endpoints, proves (4) for its contribution. This uses both Born endpoints and never asserts an unweighted outer atomic resolvent.

For the second term in (6), fix \(p=5/4\). The established low and point estimates give
\[
(1-q)D\,r_x^p:\mathcal V_f\to\mathscr H_c
\]
bounded. The free conic leg \(r_x^{-p}R_fw:\mathscr F_0\to\mathcal V_f\) is bounded. Finally \(r^\varepsilon wU^*\) is bounded for \(\varepsilon<1\), since the multiplier occurs after extraction and is bounded on its fine support. Their displayed product proves (4) for this term. No \(5/2\) estimate is assigned to \(D\).

## Genuine source part

Choose a fixed smooth fine energy factor \(f(l)\), equal to one around the total window, and keep it in its original slot. The actual source factorization is

$$
F(z)f(l)=\rho^{-p}\mathcal C(z,D_y)r_x^{-p},
\qquad p=\frac54,\qquad
\mathcal C:\mathcal V_f\to\mathcal V_c^* .
\tag{9}
$$

The weighted adjoint leg needed after multiplication by \(r^\varepsilon\) is

$$
\rho^{-p}R(\bar z)qUw\,r^\varepsilon.
\tag{10}
$$

On the source cone,

$$
Uw\,r^\varepsilon
=U r_x^{-(1-\varepsilon)}
\bigl(r_x^{1-\varepsilon}w\,r^\varepsilon\bigr),
\tag{11}
$$

and the last multiplier is bounded. The asymmetric actual child theorem and its reflection give

$$
Q(H_3-\lambda\mp i0)^{-1}Q:
L^2_{1-\varepsilon}\longrightarrow\mathcal D_{-p},
\qquad
(1-\varepsilon)+p>2.
\tag{12}
$$

The factor \(1-\eta(H_3)^2\) excludes the low child spectrum in this application. For child parameters below that support the inverse is gapped; at large negative parameter its energy estimate controls the full product graph. Fourier transformation in \(y\) consequently makes (10) bounded into the complete product graph, uniformly on the total window. The multiplier in parentheses in (11) stays to the right of that Fourier multiplier.

Pairing (10), the coefficient \(\mathcal C\), and the old bounded free leg \(r_x^{-p}R_fw\) proves the desired output weight for the energy-localized part of the last term in (6).

The off-energy block needs a different estimate. Put

$$
R_{f,\mathrm{off}}=(1-f(l))(l-z)^{-1}.
\tag{13}
$$

Smooth massive spectral calculus preserves each fixed inner weight and gains the fine form graph. Since \(r_xw\) is bounded,

$$
R_{f,\mathrm{off}}w:\mathscr F_0\longrightarrow\mathcal V_{f,1}
\tag{14}
$$

is bounded, where this subscript denotes the inner \(x\)-weight.

The unfiltered one-weight source estimate also has the fixed-weight version

$$
F:\mathcal V_{f,b}\longrightarrow\mathcal V^*_{c,b+1}.
\tag{15}
$$

This is not inferred by commuting a weight through the norm inequality in the extension note. Its annular proof has local size \(2^{-n}\); the single full-fast inverse has arbitrarily summable off-diagonal factors \(2^{-K|m-n|}\). Multiplication of that actual annular matrix by \(2^{b(m-n)}\) preserves summability for every fixed \(b\). The charge product rules and the scalar weight commutators have the same or stronger size. The fixed inner source \(U_e[l,\chi]\) has arbitrary inner input and output weights. These facts prove (15) for the global \(F\) in (5).

Combining (14)–(15) gives
\[
F R_{f,\mathrm{off}}w:
\mathscr F_0\longrightarrow\mathcal V^*_{c,2}.
\]
Choose \(a=1-\varepsilon\), and choose \(\sigma\) with \(1+\varepsilon<\sigma<2\). The asymmetric child inverse, in its product form-dual version, maps this source to \(\mathcal V_{c,-a}\). Since \(r\asymp r_x\) on the final extraction cone, the actual weighted extraction gives

$$
r^\varepsilon wU^*:
\mathcal V_{c,-(1-\varepsilon)}\longrightarrow\mathscr F_0
\tag{16}
$$

bounded. Equations (14)–(16) prove (4) for the off-energy term. In particular this proof does not assign the filtered \(5/2\) gain to an unfiltered source.

The product graph versions used here follow from the scalar charge localization identity, its weighted energy estimate and duality. The child weight commutes with \(T_y\), and its commutator with the product charge is bounded. These arguments retain the complete spectator graph at high momentum.

## Coupled opening kernel

Use exactly the coefficient of the coupled note:

$$
C(z)=w^{-2}v-(w^{-1}D_\theta)R_m(z)(w^{-1}D_\theta)^*,
\qquad
\mathcal F(z)=1+B(z)C(z).
\tag{17}
$$

The gap of \(R_m\), weighted form testing, and the first-order coefficient bounds imply that \(C\) preserves every fixed small total source weight. Its full massive feedback remains in (17).

At the fine opening \(E=e\), the solved exterior free matrix has

$$
\mathbb P_f-e
=O_\theta^*(T_x+T_y)O_\theta+\gamma P_2 .
\tag{18}
$$

A radial weight commutes with \(O_\theta\). Conjugation by \(r^\varepsilon\) changes the real kinetic form by at most
\[
\frac{\varepsilon^2}{2}\|r^{-1}u\|^2.
\]
The eighteen-dimensional Hardy constant gives the positive lower bound \(32\|r^{-1}u\|^2\) for the unperturbed kinetic form. The resulting weighted zero Green estimate, translated through the exact source inverse in the coupled note, proves

$$
\mathcal F_f(e)^{-1}:\mathscr F_\varepsilon\longrightarrow
\mathscr F_\varepsilon
\tag{19}
$$

for the small \(\varepsilon\) in (3). This is an opening statement. A uniform asymmetric matrix LAP at positive free energy is not asserted.

Every selected source kernel vector \(\xi\in\ker\mathcal F^\pm(e)\) therefore satisfies

$$
\xi=-\mathcal F_f(e)^{-1}(B^\pm(e)-B_f(e))C(e)\xi
\in\mathscr F_\varepsilon .
\tag{20}
$$

Fixed full-radius comparison errors also have the gain in (4). Their resolvent identities contain a compact-annulus source; the asymmetric free estimate places its weighted output in \(\mathscr F_\varepsilon\). The gapped massive core comparison preserves all fixed output weights. Thus using the exterior comparator in (20) retains the actual fixed core.

Smooth compact test columns for a finite border have the required weighted bounds as well. Equation (20) proves an improvement for the unbordered null vectors; it does not identify the border with a physical eigenprojection.

The reconstructed coarse field is

$$
u=-R_L^\pm(e)Uw\,C(e)\xi .
\tag{21}
$$

The source in (21) has outer weight \(1+\varepsilon\). Apply the asymmetric free nine-dimensional estimate in the spectral representation of the complete \(H_3\), including its low spectrum. For every \(0<\varepsilon'<\varepsilon\),

$$
\boxed{
u\in\mathcal V_{c,-1+\varepsilon'}^{(y)}
\subset\mathcal V_{c,-1+\varepsilon'}^{\rm total}.
}
\tag{22}
$$

Indeed the two free exponents are \(1-\varepsilon'\) and \(1+\varepsilon\), both exceed \(1/2\), and their sum exceeds two. The inclusion in (22) uses the negative sign of the output exponent. The massive component already lies in its unweighted form space by the coupled note. Actual extraction and the whole-support comparison preserve the indicated negative total form weight.

Thus the source kernel has more than its original critical weight, with the complete child spectrum retained. Neither (20) nor (22) by itself proves square integrability.

## Conditional optical-first implication

Suppose the exact original coherent return has additionally been constructed against its strict regular reference \(K_{\rm r}\), with all reflected Gram terms and every original amplitude retained. Assume its opening field initially has the improved weight from (22), its genuine comparison source has gain \(5/2\), and its undifferentiated order-two amplitude enters as an actual gain-two source. The resulting regular source then has some weight

$$
\Phi\in\mathcal Y_{1+\varepsilon'},\qquad \varepsilon'>0.
\tag{23}
$$

The strengthened [radiation-free division](su4-fast-return-radiation-free-division.md) is applicable to (23) once the exact optical identity proves zero imaginary pairing. There is no endpoint assertion at weight one.

At a zero opening, the optical identity can be justified before the opening field is in \(L^2\). If its exact reflected equation is \(Tf=g\), with \(f\in H^1_{-1+\varepsilon'}\), \(g\in H^{-1}_{1+\varepsilon'}\), and the actual pairings in that equation are defined, scalar cutoffs give an exterior energy error bounded by
\[
R^{-2}\|f\|^2_{\{R<r<2R\}}
\le C R^{-2\varepsilon'}
\|r^{-1+\varepsilon'}f\|^2_{\{R<r<2R\}}\longrightarrow0.
\]
Weighted energy testing therefore supplies the real kinetic pairing required by the exact reflected optical algebra. Once that algebra yields
\[
\operatorname{Im}\langle\Phi,(K_{\rm r}-e-i0)^{-1}\Phi\rangle=0,
\]
equation (23) puts the regular response in the unweighted physical form domain.

If the remaining reflected opening equation has the established genuine \(5/2\)-gain local interaction and the now unweighted regular response, the ordinary zero Newton bootstrap increases the opening weight by any amount below \(1/2\) per step, until it reaches \(L^2\). Reconstruction and the exact physical form equation then identify an operator-domain eigenvector.

This last implication requires that the original order-two amplitude be retained in an exact return slot whose reflected treatment closes the stated bootstrap, or in a controlled positive covariant principal. A generic gain-two local operator alone gives no positive Newton weight improvement. The present note does not replace that missing exact reflected matching by (20), positivity of a Born term, or Fredholm compactness.

The unconditional result is (4) and the opening kernel improvement (20)–(22). The full parent reconstruction, every reflected source-discrepancy slot, and the final physical kernel identification remain separate when their exact coherent return has not yet been supplied.
