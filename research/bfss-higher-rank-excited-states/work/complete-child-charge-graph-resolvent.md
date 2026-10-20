# Complete-child charge graph resolvent

Batch 068. The accepted SU(3) child-weighted critical LAP implies a resolvent estimate with one exact child charge or outer momentum at either end. The proof keeps the complete child Hamiltonian and the actual finite point subtraction. It also gives the dual source estimate for the uncompressed current of a deep cutoff: the child term is bounded, while the outer-center term gains one cone-aperture factor.

The only resolvent input is [complete-band continuum localization](su3-complete-band-continuum-localization.md), equation (6a). The additional smallness obtained after low-child compression is a different statement, proved in [low-energy current return](complete-child-low-energy-current-return.md).

## Graph estimate

Let \(q=Q_3\) be a self-adjoint physical child charge, normalized by \(q^2=H_3\), and put

$$
K=H_3+T_y,\qquad
T_y=c\,p_y^2,\qquad p_y=-i\nabla_y,\qquad c>0.
\tag{1}
$$

Let \(P=Q_M\) be the actual complementary projection from the complete-band note. Thus \(P\) removes the complete finite child point space in its specified bounded window, including the ground space. It commutes with \(q,H_3,p_y,K\). No spatial multiplier is assumed to commute with \(P\).

Write \(W=\rho_3^{-1}\), where \(\rho_3=\langle X_3\rangle\), and set

$$
R_P(z)=P(K-z)^{-1}P,\qquad
D_0=1,\quad D_1=q,\quad
D_{j+1}=\sqrt c\,p_{y_j}\quad(1\leq j\leq d).
\tag{2}
$$

For a fixed upper real energy \(B\) inside the admitted complete-band range, the input is

$$
\sup_{\substack{\operatorname{Re}z\leq B\\
\operatorname{Im}z\ne0}}
\|W R_P(z)W\|\leq C_B.
\tag{3}
$$

Then, for every \(0\leq i,j\leq d+1\),

$$
\boxed{
\sup_{\substack{\operatorname{Re}z\leq B\\
\operatorname{Im}z\ne0}}
\|W D_iP(K-z)^{-1}P D_jW\|
\leq C_{\mathrm{gr},B}.
}
\tag{4}
$$

Each expression is initially defined on the common physical core and has the bounded extension in (4). The constant is uniform in the spectral parameter in (3). It need not be uniform in \(M,B\) or rank.

The correct endpoint operators are \(WD_iP\) and their adjoints \(PD_iW\). Formula (4) does not replace either one by \(PW D_i\), nor move \(P\) past \(W\).

The argument also permits an additional complete nonnegative independent spectator in (1). Its nonnegative contribution to the weighted energy identity can be retained or dropped. No spectator spectral truncation is needed.

## Weighted charge identity

For a scalar physical multiplier \(v\), the actual first-order charge has a local multiplier commutator, with

$$
|[q,v]|\leq C|\nabla_{X_3}v|.
\tag{5}
$$

In particular,

$$
B_i=[D_i,W],\qquad
|B_1|\leq C\rho_3^{-2}\leq CW,\qquad
B_{j+1}=0 .
\tag{6}
$$

The scalar multiplier \(W\) commutes with each \(B_i\). Expanding the charge forms therefore gives the exact weighted identity

$$
\sum_{i=1}^{d+1}\|D_i(Wu)\|^2
=\operatorname{Re}\langle W^2u,Ku\rangle
+\sum_{i=1}^{d+1}\|B_i u\|^2.
\tag{7}
$$

It holds first on the physical core and then in the form domain by approximation. Only the commutator of the scalar weight with the charge is used. The complete bosonic and fermionic child interactions remain in \(q^2=H_3\).

Take \(u=R_P(z)Wf\). The resolvent equation is

$$
(K-z)u=PWf.
\tag{8}
$$

By (3), \(\|Wu\|\leq C_B\|f\|\). Substituting (8) into (7), with \(a=\operatorname{Re}z\), gives

$$
\begin{aligned}
\sum_{i=1}^{d+1}\|D_i(Wu)\|^2
&=a\|Wu\|^2+
\operatorname{Re}\langle Wu,WPWf\rangle
+\sum_i\|B_iu\|^2\\
&\leq C_B'\|f\|^2.
\end{aligned}
\tag{9}
$$

Here \(a_+\leq\max\{B,0\}\), \(\|WPW\|\leq1\), and (6) controls the final term. Since

$$
WD_i u=D_i(Wu)-B_i u,
\tag{10}
$$

equation (9) proves (4) with \(j=0\). Taking adjoints at \(\bar z\) proves it with \(i=0\).

For \(j\geq1\), take \(f\) in the common core and set \(u=R_P(z)D_jWf\). The just-proved adjoint estimate gives \(\|Wu\|\leq C\|f\|\), and now

$$
(K-z)u=PD_jWf.
\tag{11}
$$

The source term in (7) is estimated in its actual order:

$$
\begin{aligned}
\bigl|\langle W^2u,PD_jWf\rangle\bigr|
&=\bigl|\langle D_jPW^2u,Wf\rangle\bigr|\\
&\leq \|D_jW^2u\|\,\|f\|\\
&\leq
\left(\|D_j(Wu)\|+C\|Wu\|\right)\|f\|.
\end{aligned}
\tag{12}
$$

The first inequality uses \(D_jP=PD_j\) and \(\|P\|\leq1\). The second uses
\(D_jW^2u=W D_j(Wu)+[D_j,W]Wu\).
Thus (7), (11) and (12), followed by one scalar absorption, bound every \(\|D_i(Wu)\|\) by \(C\|f\|\). Equation (10) completes (4).

This proves all mixed graph entries directly. It does not infer an off-diagonal resolvent estimate from two diagonal weighted bounds by a Cauchy–Schwarz inequality for a complex resolvent.

## Dual source

For vectors \(f_0,\ldots,f_{d+1}\) in a common dense core, define the form source

$$
F=Wf_0+\sum_{j=1}^{d+1}D_jWf_j.
\tag{13}
$$

Equations (3) and (4) imply

$$
\boxed{
\sum_{i=0}^{d+1}
\|WD_i R_P(z)F\|^2
\leq C\sum_{j=0}^{d+1}\|f_j\|^2.
}
\tag{14}
$$

The resulting map extends continuously to the completion of these represented sources. In particular, the exact child charge and outer momenta may act on the source side, where the resolvent still contains \(P\) immediately adjacent to itself. No boundedness of a spatially commuted projection is used.

Equivalently, put
\(\mathcal A u=(Wu,WD_1u,\ldots,WD_{d+1}u)\).
The block operator \(\mathcal A R_P(z)\mathcal A^*\) is bounded uniformly in the range of (3). Consequently, for two sources of the form (13), with coefficient vectors \(f\) and \(g\),

$$
|\langle F,R_P(z)G\rangle|
\leq C\|f\|_{\oplus L^2}\|g\|_{\oplus L^2}.
\tag{15}
$$

This is the source pairing used below. Formula (15) refers to the represented form sources and does not assert an ordinary \(L^2\) bound on an unfiltered differential source.

## Deep cutoff current

Let \(r=\langle y\rangle\), \(0<\varepsilon\leq1\), and let \(\eta\) be a smooth real scalar function whose derivatives are supported in a fixed interval \([\alpha,\beta]\Subset(0,\infty)\). Set

$$
\chi_\varepsilon=\eta\!\left(\frac{\rho_3}{\varepsilon r}\right),
\qquad
C_\varepsilon=[K,\chi_\varepsilon].
\tag{16}
$$

On the transition collar \(\rho_3\asymp\varepsilon r\),

$$
|\nabla_{X_3}\chi_\varepsilon|
\leq\frac{C}{\varepsilon r}\leq C\rho_3^{-1},
\qquad
|\nabla_y\chi_\varepsilon|
\leq\frac C r\leq C\varepsilon\rho_3^{-1}.
\tag{17}
$$

Define the multiplier coefficients

$$
A_i=[D_i,\chi_\varepsilon],\qquad
a_i=W^{-1}A_i.
\tag{18}
$$

The order-zero matrices \(A_i\) commute with the scalar \(W\). Equations (5) and (17) give

$$
\|a_1\|\leq C,\qquad
\|a_{j+1}\|\leq C\varepsilon.
\tag{19}
$$

The exact current identity is

$$
\begin{aligned}
C_\varepsilon
&=\sum_{i=1}^{d+1}(D_iA_i+A_iD_i),\\
C_\varepsilon u
&=\sum_{i=1}^{d+1}D_iW(a_i u)
+W\sum_{i=1}^{d+1}a_iD_i u.
\end{aligned}
\tag{20}
$$

No coefficient is commuted through a charge or through \(P\). The identity uses first-order source representations and does not require expanding a second derivative of \(\chi_\varepsilon\).

Write \(C_{\mathrm c}=qA_1+A_1q\) and \(C_{\mathrm y}=C_\varepsilon-C_{\mathrm c}\). In the representation (13), equation (20) gives the bounds

$$
\begin{aligned}
\|f(C_{\mathrm c}u)\|_{\oplus L^2}
&\leq C\bigl(\|u\|+\|qu\|\bigr),\\
\|f(C_{\mathrm y}u)\|_{\oplus L^2}
&\leq C\varepsilon
\left(\|u\|+\sum_j\|\sqrt c\,p_{y_j}u\|\right).
\end{aligned}
\tag{21}
$$

Thus the graph output in (14) of \(R_P(z)C_{\mathrm c}u\) is bounded by the first line, while that of \(R_P(z)C_{\mathrm y}u\) gains \(\varepsilon\).

For example, let \(F_*(K)\) be any fixed bounded total-energy factor of compact spectral support. Nonnegativity of \(H_3,T_y\) gives
\(\|qF_*(K)\|+\sum_j\|\sqrt c\,p_{y_j}F_*(K)\|\leq C_{F_*}\).
Equations (15) and (21) then imply

$$
\begin{aligned}
\|F_*(K)^* C_{\mathrm c}^*R_P(z)C_{\mathrm c}F_*(K)\|
&\leq C_{F_*},\\
\|F_*(K)^* C_{\mathrm c}^*R_P(z)C_{\mathrm y}F_*(K)\|
&\leq C_{F_*}\varepsilon,\\
\|F_*(K)^* C_{\mathrm y}^*R_P(z)C_{\mathrm y}F_*(K)\|
&\leq C_{F_*}\varepsilon^2.
\end{aligned}
\tag{22}
$$

The opposite mixed order has the same bound. These are bounded extensions of form pairings, with the displayed filters and actual finite point subtraction.

If a fixed outer annular cutoff is added, its derivative gives the same outer estimate whenever its support also satisfies \(\rho_3\leq C\varepsilon r\). An annular derivative supported where that geometric condition fails cannot be assigned the \(\varepsilon\) factor from (17).

## Smallness boundary

The child derivative of the ratio cutoff has size \((\varepsilon r)^{-1}\). On its collar, multiplication by the inverse critical child weight contributes \(\rho_3\asymp\varepsilon r\), so the factor in \(a_1\) is of order one. Consequently (3)–(22), by themselves, give no small cone-aperture factor for the child current.

Restricting only the input \(u\) to child energies \(H_3\leq\delta\) makes the term \(a_1qu\) in (20) at most \(C\sqrt\delta\,\|u\|\). It does not make the source coefficient \(a_1u\), in the term \(qW(a_1u)\), small. A low-energy gain for the whole current requires an additional estimate that respects both terms and their coefficient order.

The [compressed low-energy current theorem](complete-child-low-energy-current-return.md) supplies that additional estimate using both spectral compression and a shifted child weight. It is not obtained by moving \(a_1\) past the charge in (20), by deleting the term \(qA_1\), or by turning the generic bound (4) into a claim of smallness.

The present note proves the full graph and dual-source control needed before that compression. It retains the complete SU(3) continuum, all independent outer momenta, and the actual \(Q_M\) projection. It does not identify or cancel the remaining global synthesis current of the physical higher-rank Hamiltonian.
