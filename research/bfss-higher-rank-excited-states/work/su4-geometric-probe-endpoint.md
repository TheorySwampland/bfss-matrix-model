# SU(4) geometric probe endpoint

Date: 2026-10-22. Batch: 076. Status: the actual two zero-inverse endpoints, after one fixed original-child spectral factor, belong to a conjugate graph of order \(1+q\) for the complete geometric generator and its actual parent-ground correction. The complete penalty Schur columns have two such derivatives. This matches the literal source spaces to the sharp first-resolvent boundary theorem; the constants of its shrinking-energy application are not asserted uniform. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Original endpoint

Keep all objects of [double zero probe return](su4-double-zero-probe-return.md):

$$
\begin{gathered}
H=H_3=Q^2,\qquad h=H+C_3C_3^*,\qquad
Q_h=1-\mathbf1_{\{0\}}(h),\\
E_a(\zeta)=r_x^{-a}C_3^*Q_d(\zeta),\qquad
L_a(\zeta)=h^{-1}Q_hE_a^\#(\zeta),\\
S(\zeta)=Q_d^\#(\zeta)B_3,\qquad
Z(\zeta)=h^{-1}Q_hS(\zeta),\qquad
0<q<a<\frac12.
\end{gathered}
\tag{1}
$$

The left column has the complete infinite source space. Put \(T=L_a\) or \(Z\). The established actual bounds are

$$
\rho^qT\in\mathcal B,\qquad
\rho^{q+1}QT\in\mathcal B.
\tag{2}
$$

They are uniform on a fixed small parameter disk and hold for every prescribed finite fast-parameter derivative. The actual ground forcing and every source cross coupling are retained.

Let \(G=G_3\) be the complete balanced geometric generator. The new [unfiltered geometric estimate](su3-unfiltered-geometric-charge-bound.md) proves

$$
\|\rho^sGu\|
\le C_s\bigl(\|\rho^{s+1}Qu\|+\|\rho^su\|\bigr)
\tag{3}
$$

on its displayed weighted charge domain. Unlike the original homogeneous generator, \(G\) is the true geometric operator for which the established ordinary higher charge currents are available.

## Original-child forcing of the left column

For \(Z\), [inverse probe opening moment](su3-inverse-probe-opening-moment.md), equation (15), already proves \(HZ\in\mathcal H_t\) for every \(t<5/2\). A form-source version of the same massive opening identity gives the needed actual statement for \(L_a\).

Use exactly the one jointly normalized whole-band comparison
\[
hJ_d=I(k+\gamma)+E_h,\qquad
E_h:H_b^1\longrightarrow\mathcal Y_{b+5/2}
\]
from that note. The source of \(L_a\) is
\[
f=Q_hE_a^\#,
\qquad E_a^\#:\mathscr C_3\to\mathcal Y_{a+2}.
\]
Its removed ground term has range in \(\mathcal H_{a+2}\), because \(a+2<5/2\). Thus \(f\) has the same displayed form-source placement.

Reflect the actual identity and apply it to \(hL_a=f\):

$$
(k+\gamma)I^*L_a=J_d^*f-E_h^*L_a.
\tag{4}
$$

The first term belongs to opening \(H^{-1}_{a+2}\). The second belongs to \(H^{-1}_{q+5/2}\), since \(L_a\in\mathcal D_q\). The massive inverse therefore gives \(I^*L_a\in H^1_{q+2}\), using \(q<a\). The unweighted opening graph identifies this weighted inverse with the original extracted coefficient.

Every original row remains
\[
C_b=\sqrt\gamma\,(Iw_b+\Delta_b),\qquad
\Delta_b^*:\mathcal H_q\to\mathscr C_{3,q+2}.
\]
Consequently (4) and (2), followed by the original reconstruction, prove

$$
C_3^*L_a\in\mathcal B(\mathscr C_3,\mathscr C_{3,q+2}),
\qquad
C_3C_3^*L_a\in\mathcal B(\mathscr C_3,\mathcal H_{q+2}).
\tag{5}
$$

The finite probe coordinate is included, with unit child source weight. Combining (5) with the literal equation for \(L_a\), and using the already established finite-column result for \(Z\), yields

$$
\boxed{
HT=hT-C_3C_3^*T\in\mathcal B(\text{its source},\mathcal Y_{q+2}),
\qquad T=L_a,Z.
}
\tag{6}
$$

This is an equation for the original \(H\), derived from the unchanged modified reference. It assigns no additional physical moment to \(T\) itself.

## Fixed geometric graph

Choose one real \(\psi\in C_c^\infty(\mathbb R)\), equal to one on the zero interval under consideration, and put \(v=\psi(H)T\). The fixed weighted physical functional calculus and (2), (6) give

$$
v\in\mathcal H_q,\qquad
Qv\in\mathcal H_{q+1},\qquad
Hv=\psi(H)HT\in\mathcal H_{q+2}.
\tag{7}
$$

The last passage uses the actual form-to-Hilbert placement \(\psi(H):\mathcal Y_{q+2}\to\mathcal H_{q+2}\). The middle one uses \(Q\psi(H)=\psi(H)Q\); no spatial weight is commuted through a spectral projection.

Apply (3) first to \(v\), and then to \(Qv\). Equation (7) pays both applications. The true first charge current \(Q_1=[Q,G]\) has the weighted estimate
\[
\|\rho^qQ_1u\|\le C_q\|u\|_{\mathcal D_q}.
\]
It follows from its bounded principal differential coefficients and its established charge-graph bound, as in the ground-derivative proof. The distribution identity \(QGv=GQv+Q_1v\) now has both terms on the right in \(\mathcal H_q\). Closedness of the maximal physical charge gives

$$
\boxed{G\psi(H)T\in\mathcal B(\text{its source},\mathcal D_q).}
\tag{8}
$$

There is a useful interpolation consequence of (3):

$$
\boxed{\langle G\rangle^\theta:\mathcal D_\theta\longrightarrow L^2
\quad\text{bounded},\qquad 0\le\theta\le1.}
\tag{9}
$$

For a direct justification, interpolate the analytic family
\[
\langle G\rangle^z\rho^{-z}(H+c)^{-1/2},\qquad 0\le\operatorname{Re}z\le1,
\]
with a fixed \(c>0\). On the zero boundary its factors are bounded. On the one boundary, (3) and the scalar charge product rule bound the norm by a polynomial in \(|\operatorname{Im}z|\). An exponential damping factor permits the three-lines argument, followed by its removal. The right factor realizes precisely the weighted charge graph. Bounded truncations of \(\langle G\rangle\) and core approximation justify the domain passage.

Using (9) on (8), and the spectral inequality controlling \(\langle G\rangle^{1+q}\) by \(1+\langle G\rangle^qG\), proves

$$
\boxed{
\langle G\rangle^{1+q}\psi(H)T\in\mathcal B,
\qquad T=L_a,Z,
\qquad 0<q<a<\frac12.
}
\tag{10}
$$

Thus the source graph is now for the actual geometric generator itself. All constants refer to one fixed \(\psi\), not to a shrinking spectral cutoff.

## Complete Schur column

Let \(D\) and \(B_0\) be the full persistent source and finite original-ground coupling from the original zero-Schur reconstruction. The latter is distinct from \(B_3\). The actual source estimates give
\[
\psi(H)D\in\mathcal D_2,\qquad
\psi(H)B_0\in\mathcal D_2.
\]
Their images under \(H\) also have weight two: for \(D\), use the same proved low-opening estimate with the fixed compact filter \(t\psi(t)\); for \(B_0\), use its actual second moment and fixed weighted functional calculus.

Apply the argument for (8) at \(q=1\) to either of these columns. Its first charge already has weight two and its Hamiltonian image has weight two. Hence the first geometric image lies in \(\mathcal D_1\). Equation (3) then permits one more application of \(G\), and gives

$$
\boxed{
\langle G\rangle^2\psi(H)D\in\mathcal B,
\qquad
\langle G\rangle^2\psi(H)B_0\in\mathcal B.
}
\tag{11}
$$

The source space of \(D\) is still infinite dimensional. Equation (11) is not a weighted estimate for the inverse of its full source Gram.

## Parent ground and sharp boundary theorem

Put \(P_0=1-\Pi_0(H)\). The actual ground derivative result in [unfiltered geometric charge bound](su3-unfiltered-geometric-charge-bound.md) proves
\[
K_{3,\mathrm g}=P_0GP_0-G\in C^2(G)
\]
as a bounded finite-rank self-adjoint correction. Set \(\widehat G=P_0GP_0\). It is self-adjoint on \(D(G)\), and the bounded \(C^1(G)\) correction makes the second-power graph domains equivalent. Interpolation therefore transfers (10)–(11) to \(\widehat G\), and \(P_0\) commutes with that corrected generator:

$$
\boxed{
\langle\widehat G\rangle^{1+q}\psi(H)P_0T\in\mathcal B,
\qquad
\langle\widehat G\rangle^2\psi(H)D\in\mathcal B,
\qquad
\langle\widehat G\rangle^2\psi(H)B_0\in\mathcal B.
}
\tag{12}
$$

The same correction preserves the established ordinary \(C^3\) resolvent regularity. Its first current on \(P_0\) is exactly the compression of the original geometric current. The order-\(\lambda\) strict estimate on fixed relative positive shells from [geometric generator bridge](su3-geometric-recursive-generator-bridge.md), equation (21), therefore still applies. This paragraph concerns the original \(H\), not a substituted \(h\).

The sharp theorem relevant to these sources is Boutet de Monvel–Georgescu–Sahbani, *Boundary Values of Regular Resolvent Families*, Helvetica Physica Acta 71 (1998), Theorem A(a). Its [author-provided full text](https://www.researchgate.net/publication/298941712_Boundary_values_of_regular_resolvent_families) states: a resolvent family with a spectral gap and regularity \(C^{s+1/2}(\widehat G)\) has boundary values locally of Hölder–Zygmund class \(\Lambda^{s-1/2}\), between the conjugate Besov spaces \(\mathscr H_{s,\infty}\) and \(\mathscr H_{-s,1}\). Here a spectral gap means that the spectrum is not all of \(\mathbb R\); the semibounded original Hamiltonian meets that hypothesis. The intervals must have a strict conjugate estimate.

For noninteger \(s-1/2\in(0,1)\), this is ordinary Hölder continuity. The embeddings
\[
D(\langle\widehat G\rangle^s)=\mathscr H_{s,2}
\subset\mathscr H_{s,\infty},\qquad
\mathscr H_{-s,1}\subset\mathscr H_{-s,2}
\]
give the corresponding Hilbert graph pairing. Thus with \(s=1+q<3/2\), ordinary \(C^2\) regularity is sufficient for this sharp local exponent; a third relative current is not intrinsically required by this theorem. Its explicit \(C^2\), \(1/2<s<3/2\) consequence is also recorded in [Martin (2018), Corollary 3.4](https://www.numdam.org/item/10.5802/cml.46.pdf).

Equations (12) and the actual original strict current verify its source and conjugacy hypotheses on each fixed positive shell. They do not bound the theorem's constant as the shell approaches zero. In particular, writing \(K_\delta=H/\delta\), the now matched local statement has the form

$$
\left\|
U_1^*\bigl[(K_\delta-z)^{-1}-(K_\delta-w)^{-1}\bigr]U_2
\right\|
\le C_{\delta,q}|z-w|^{1/2+q},
\tag{13}
$$

with the appropriate fixed-low-energy columns from (12) and fixed compact subintervals of one relative shell. The constant \(C_{\delta,q}\) remains explicit as an uncontrolled family here. Ordinary \(C^2\) or \(C^3\) regularity of \(H\) does not make it uniform for \(K_\delta\).

The actual positive zero expansion in [positive probe zero expansion](su4-positive-probe-zero-expansion.md) separately gives \(F_a-P_a=O(\lambda^{1+q})\) through the complete Schur reconstruction. To turn this into a two-point Hölder estimate above \(1/2\), one still needs the quantitative constant in (13), or a compatible actual relative-second-current construction. The persistent child-ground contribution survives parent ground removal and is not deleted by (12). All original point and ground principal coordinates, penalty terms and source couplings remain unchanged.
