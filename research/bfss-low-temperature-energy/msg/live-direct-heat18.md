# Direct live heat investigation

Lacia investigated the direct heat branch requested in [live-next-task18.md](live-next-task18.md), starting from the complete [ordered live curl comparison](../work/ordered-live-curl-comparison.md). The complete entry and problem had already been read. The new frozen-family and reference-number calculations in [live-next-response18.md](live-next-response18.md) were incorporated when they became available; their independent review remains with the parent.

The strongest result of this branch is an explicit residual-gauge obstruction to a proposed shortcut: the projected partial trace of the raw fast Gaussian vacuum has strictly positive charged slow components. It therefore cannot be bounded by a reference fast representation sum in which every charged contribution carries an excitation penalty proportional to the separation. This happens on a commuting \(2+1\) block orbit strictly inside a fixed spectral box. The effect is compatible with an \(O(r^{-2})\) slow angular derivative cost, which explains why a controlled bosonic change of frame can repair the heat argument whereas a pointwise fiber trace cannot supply that repair.

Two other genuinely distinct checks exclude generic shortcuts. The actual live fast vector fields are not a product-coordinate distribution, already for two rank-one blocks. Separately, generic matrix-potential heat domination fails even for arbitrarily small pure gauge connections on a fixed Dirichlet domain. Neither statement is a BFSS thermal counterexample. A precise partial-trace Golden–Thompson target survives, but it needs a new estimate with the correct slow representation content.

No canonical file or status was changed. The actual Gaussian charge calculation and finite-cap extension passed the separate [independent check](raw-vacuum-charge18.md). During this investigation, the parent completed the integrated [ordered live reference heat source](../work/ordered-live-reference-heat.md) using the full bosonic and fermionic changes of frame. The results below are supplementary evidence for why those transformations are needed; they are not reported as a remaining obstruction to that dressed theorem. No separate canonical source is proposed.

## Exact heat target

Let \(\mathscr S\) be the complete canonical slow space, including slow fermions, and let \(\mathscr F\) include the fast bosons, all fast fermions, and any finite external factor assigned to it. The physical residual projection is \(P\), acting on both factors and generally moving the slow block coordinate. Suppose the actual comparison on its common Dirichlet domain reads

\[
H\ge\alpha H_{{\rm ch},m}\otimes I+L-C,
\qquad \alpha>0,
\qquad L\ge0,
\tag{1}
\]

where both retained forms commute with \(P\). The already proved live theorem supplies such a structure after the displayed bounded curvature defect is included in \(C\); the parent's new frozen-family estimate supplies a different \(L\) without block derivatives, conditional on its completed review. The mass terms can be assigned with their actual nonnegative coefficients rather than altered implicitly.

Golden–Thompson on the invariant subspace gives a positive sandwich. With the usual trace-ideal hypotheses, or first in a finite Galerkin approximation with a justified limiting argument, put

\[
R_\beta=\operatorname{Tr}_{\mathscr F}(P e^{-\beta L})\ge0.
\]
\[
\operatorname{Tr}_{P}e^{-\beta H}
\le e^{\beta C}
\operatorname{Tr}_{\mathscr S}
\left(e^{-\beta\alpha H_{{\rm ch},m}/2}
R_\beta
e^{-\beta\alpha H_{{\rm ch},m}/2}\right).
\tag{2}
\]

An initially unbounded positive partial trace is interpreted as an extended positive form. Equation (2) retains the complete slow matrix potential without replacing it by a scalar minimum. It also retains the actual residual projection. A proof must still address the common physical boundary and the limiting step; writing (2) does not prove a bound on \(R_\beta\).

Decompose the slow space into residual types,

\[
\mathscr S=\bigoplus_\lambda V_\lambda\otimes\mathscr M_\lambda,
\qquad
H_{{\rm ch},m}=\bigoplus_\lambda I_{V_\lambda}\otimes h_\lambda.
\tag{3}
\]

A sufficient estimate for the desired multiplicity sum would be

\[
R_\beta\le
\bigoplus_\lambda
\frac{w_{\lambda^*}(\beta)}{\dim V_\lambda}
I_{V_\lambda}\otimes I_{\mathscr M_\lambda}.
\tag{4}
\]

Then (2) gives \(e^{\beta C}\sum_\lambda w_{\lambda^*}(\beta)\operatorname{Tr}_{\mathscr M_\lambda}e^{-\beta\alpha h_\lambda}\). The dimension denominator is necessary. A coarse bound \(R_\beta\le c_\beta I\) instead gives the full slow trace; it does not retain the vacuum/singlet term and charged excitation bookkeeping needed by the existing recursive argument.

The existing [two-block Gauss heat theorem](../work/two-block-gauss-heat.md) reaches a representation sum after canonicalization makes the reference fast number independent of the internal variable. Its remaining unitary connection differentiates the residual-fixed scalar center. Those complementary-variable hypotheses are not supplied by the present live momentum completion alone.

## Raw Gaussian on a physical orbit

Take \(p=2,q=1,N=3\), choose \(R>0\) and \(\tau>0\), and let \(n\in S^2\). Write \(P_n=(I+n\cdot\sigma)/2\). The traceless physical block tuple

\[
B_1^+=\frac R3I_2,\quad B_1^-=-\frac{2R}3,
\qquad
B_2^+=\tau R P_n-\frac{\tau R}3I_2,
\quad B_2^-=-\frac{\tau R}3,
\quad B_j=0\ (j\ge3)
\tag{5}
\]

has commuting blocks and rectangular differences

\[
e=RI_2,\qquad D_2=\tau R P_n,\qquad D_j=0\quad(j\ge3).
\tag{6}
\]

For any fixed box with \(a>1,b>0\), choose \(r<R<ar\) and \(0<\tau R<br\). Thus the entire orbit is strictly inside the distinguished-gap and transverse-amplitude box. The upper-block \(SU(2)\) acts by rotating \(n\), and the other residual central action fixes the Gaussian used below. No amplitude, curvature, or normal-coordinate assumption has been substituted for the actual box.

Let \(w=\sqrt{1+\tau^2}\). The raw positive-curl Gaussian precision has color eigenvalues

\[
A_{22}(n)=R\,[w^{-1}P_n+(I-P_n)],
\qquad
A_{jj}(n)=R\,[wP_n+(I-P_n)]\quad(3\le j\le9).
\tag{7}
\]

Let \(v(n)\in L^2(\mathbb C^{16})\) be the corresponding normalized real positive Gaussian. It satisfies \(v(gn)=U_{\rm fast}(g)v(n)\). Its overlap is exact:

\[
\langle v(n'),v(n)\rangle=K(n\cdot n'),
\qquad
K(x)=\left(\frac{1-\chi}{1-\chi(1+x)/2}\right)^8,
\qquad
\chi=\left(\frac{w-1}{w+1}\right)^2\in(0,1).
\tag{8}
\]

To verify every normalization, the overlap for proper complex Gaussians with positive precisions \(A,B\) in complex dimension \(d\) is

\[
\langle\phi_A,\phi_B\rangle
=\frac{2^d\sqrt{\det A\det B}}{\det(A+B)}.
\tag{9}
\]

For one color pair \(A(n)=cI+d\,n\cdot\sigma\), the determinant of the sum is \(4c^2-2d^2(1+x)\). Each of the eight transverse pairs contributes \((1-\chi)/(1-\chi(1+x)/2)\); the reciprocal longitudinal eigenvalue has the same \(\chi\). The overall scale \(R\) and the ambient Gaussian coefficient \(N\) cancel. In particular, the overlap is independent of the separation.

## Projected partial trace

For the moment take the slow orbital Hilbert space \(L^2(S^2,dn)\) with normalized rotation-invariant measure, the full fast bosonic fiber, and the actual combined \(SU(2)\) invariant projection. Let \(P_0(n)=|v(n)\rangle\langle v(n)|\). The map \((Jf)(n)=f(n)v(n)\) is an equivariant isometry. The only invariant scalar functions on this orbit are constants, so

\[
P P_0=|\Psi\rangle\langle\Psi|,
\qquad \Psi(n)=v(n),\qquad \|\Psi\|=1.
\]
\[
R_0:=\operatorname{Tr}_{\rm fast}(P P_0),
\qquad
R_0(n,n')=K(n\cdot n').
\tag{10}
\]

This positive slow operator has trace one, but it is not the slow singlet projection. On spin \(\ell\), its eigenvalue is

\[
c_\ell=\frac12\int_{-1}^{1}K(x)P_\ell(x)\,dx.
\tag{11}
\]

In particular,

\[
c_1=\frac12\int_0^1x[K(x)-K(-x)]\,dx>0,
\qquad
c_1=\frac{4\chi}{3}+O(\chi^2)
=\frac{\tau^4}{12}+O(\tau^6).
\tag{12}
\]

Strict positivity follows from the strict increase of \(K\), without an asymptotic approximation. In fact every integer-spin coefficient is positive: Rodrigues' formula and \(\ell\) integrations by parts give

\[
c_\ell=\frac1{2^{\ell+1}\ell!}
\int_{-1}^1K^{(\ell)}(x)(1-x^2)^\ell\,dx>0.
\tag{13}
\]

The Gaussian is invariant under the residual central phase and under the center of upper \(SU(2)\), so the integer-spin representation content in (11) is compatible with the actual residual group. Extra trivial fermion or external spectator factors do not remove the effect. A varying normalized fermion factor cannot make a varying bosonic Gaussian ray constant; an explicit fermion product may change which nontrivial type has positive weight, but not the underlying distinction between an equivariant vacuum bundle and a fixed trivial vacuum line.

The orbit calculation is a kinematic test of (4). It does not replace the full slow Hamiltonian by the spherical Laplacian. Nonzero representation weight is stable under small generic perturbations of the block tuple because the positive oscillator precision and normalized Gaussian depend smoothly on it. Thus an assertion of vanishing charged vacuum weight cannot be recovered merely by excluding this lower-dimensional commuting orbit from an otherwise open spectral-box domain.

For a nonnegative raw bosonic excitation family with vacuum \(P_0(B)\), positivity gives \(e^{-\beta L(B)}\ge P_0(B)\). Since the combined projection commutes with this family, its projected partial trace is at least \(R_0\). Consequently a bound of the form (4) in which every nontrivial \(w_\lambda\) tends to zero at low fast temperature is impossible before the \(B\)-dependent Gaussian frame is transformed. With \(R\to\infty\) and \(\tau\) fixed, (12) stays positive while any reference charged weight with a gap proportional to \(R\) decays exponentially. A scalar allowance \(o(R)\) in the Hamiltonian cannot compensate for that mismatch at fixed \(\beta\).

## Slow angular scale

The effect has the scale of a slow geometric derivative, not a fast excitation. The exact Casimir moment of (11) is

\[
\sum_{\ell\ge0}(2\ell+1)\ell(\ell+1)c_\ell
=2K'(1)=\frac{8\chi}{1-\chi}.
\tag{14}
\]

The induced Hilbert--Schmidt metric of the orbit (5) is \((\tau R)^2|dn|^2/2\). With kinetic coefficient \(1/(2N)\), the angular flat-kinetic expectation of this normalized orbit section is therefore

\[
\frac{8\chi}{N\tau^2R^2(1-\chi)}.
\tag{15}
\]

This is a calculation of the angular derivative along the orbit, not a claim that the physical slow Hilbert space is supported on that measure-zero orbit. It identifies the correct local scale and is consistent with the already proved Gaussian Fisher allowance. A full bosonic squeeze makes the vacuum a fixed trivial line and moves precisely this sort of variation into the complete child derivative. Omitting that derivative comparison while keeping reference charged excitation weights has no justification from the fiber trace alone.

## Finite cap extension

The raw-vacuum calculation also has a genuine fixed Dirichlet-cap version. Since \(q=1\), the simultaneous row and column cap is simply

\[
\sum_{j=2}^9|z_j|^2<\frac{\Lambda^2}{R}.
\tag{C1}
\]

If the specified box lower gap is \(r=R/c\) with fixed \(1<c<a\), then its cap parameter \(L\) gives exactly (C1) with \(\Lambda=\sqrt c\,L\). Choose \(\tau c<b\). All box and cap constants can therefore remain fixed as \(R\to\infty\).

At each orbit point let \(H_{\rm osc}^D(n)-E_0\) be the scalar, charge-free positive-curl oscillator shifted by its full-space ground energy and restricted to the ball (C1). The domain is smooth, bounded, connected, and invariant under the residual action. Its ground state \(v_\Lambda(n)\) is unique and positive. The coordinate scaling \(Y=R^{-1/2}u\) shows that its ground energy is exactly \(R\varepsilon_\Lambda\), where \(\varepsilon_\Lambda>0\) depends on \(\tau,\Lambda\) but not on \(R\) or \(n\). Uniqueness fixes an equivariant positive ground-state family.

The already proved [Gaussian cutoff cost](../work/bounded-shear-gaussian-cap.md#frozen-oscillator-cost), with inner radius \(\Lambda/2\), outer radius \(\Lambda\), \(N=3\), and \(g=1+\tau^2\), gives the explicit bound

\[
\delta_\Lambda
=2\exp\left[-3\left(\frac{\Lambda^2}{8\sqrt g}-16\log9\right)\right],
\qquad
0<\varepsilon_\Lambda\le\bar\varepsilon_\Lambda
:=\frac{g\delta_\Lambda}{3\Lambda^2(1-\delta_\Lambda)}
\longrightarrow0,
\tag{C2}
\]

for \(\Lambda\) large enough that \(\delta_\Lambda<1\). This is a trial-state estimate for the actual Dirichlet oscillator, not an assumed typicality statement.

The full-space oscillator gap is at least \(R\). Extend \(v_\Lambda(n)\) by zero and apply the full-space spectral gap to get

\[
|\langle v(n),v_\Lambda(n)\rangle|^2\ge1-\bar\varepsilon_\Lambda,
\qquad
\|v_\Lambda(n)-v(n)\|\le\sqrt{2\bar\varepsilon_\Lambda},
\tag{C3}
\]

where positivity fixes the phase and the estimate is uniform on the orbit. The corresponding Gram kernel \(K_\Lambda(n\cdot n')\) differs uniformly from \(K\) by at most \(2\sqrt{2\bar\varepsilon_\Lambda}\). Its spin-one eigenvalue therefore satisfies

\[
|c_{1,\Lambda}-c_1|\le\sqrt{2\bar\varepsilon_\Lambda}.
\tag{C4}
\]

Fix any desired positive reference excitation coefficient \(\nu\). A sufficiently large but fixed cap radius gives \(c_{1,\Lambda}>c_1/2>0\) and \(\varepsilon_\Lambda<\nu/2\). Since the ground projection is a positive summand of the capped heat operator,

\[
\left.\operatorname{Tr}_{\rm fast}
\left(P e^{-\beta[H_{\rm osc}^D(B)-E_0]}\right)
\right|_{\ell=1}
\ge c_{1,\Lambda}e^{-\beta R\varepsilon_\Lambda}I_{\ell=1}.
\tag{C5}
\]

A reference Fock representation with a trivial vacuum and excitation gap at least \(\nu R\) has every fixed nontrivial representation weight bounded by \(C e^{-\beta\nu R}\) for large \(\beta R\); this follows already by bounding it by the total nonvacuum trace of finitely many bosonic and fermionic modes. Thus (C5) cannot be bounded by such a charged reference weight times \(e^{\beta o(R)}\). This is the same obstruction on a fixed physical cap, without claiming a literal zero mode in a Dirichlet oscillator.

The tested operator here is the scalar raw positive-curl frozen oscillator family used in a proposed fiber simplification. Its Dirichlet boundary is retained throughout. A reference number family with the same raw Gaussian has the same full-fiber vacuum obstruction; its cap cutoff cost must be computed with its own kinetic coefficient. Neither is the complete ambient Hamiltonian with its live slow derivatives, slow matrix potential, and all orbital generators. Those additional structures affect a valid physical heat comparison.

## Live coordinate obstruction

The independently checked [live distribution calculation](live-distribution-check18.md) is an exact rank-one geometric result. With \(p=q=1\), fixed distinguished gap \(e>0\), transverse differences \(d_j=\sqrt2x_j\), and normalized real and imaginary fast coordinates \(y_j,w_j\), the principal fields of \(\Pi_{\rm live}\) are

\[
V_j=\partial_{y_j}-\frac{2d_j}{S}\sum_l y_l\partial_{d_l},
\qquad
W_j=\partial_{w_j}-\frac{2d_j}{S}\sum_l w_l\partial_{d_l},
\qquad S=e^2+|d|^2.
\tag{16}
\]

At the fast origin,

\[
[V_i,V_j]=\frac2S(d_i\partial_{d_j}-d_j\partial_{d_i}).
\tag{17}
\]

The sixteen fast fields project isomorphically to the fast coordinate tangent space, so their span contains no nonzero pure slow vector. Their bracket is such a vector for \(d\ne0\). The note also proves non-involutivity away from the fast origin and on a regular residual-gauge quotient patch. Hence no local product-coordinate change can turn this selected fast distribution into all the fast coordinate derivatives. A rotation involving the full slow and fast supercharge column is not excluded.

## Matrix-potential and partial-trace caution

The separately checked [matrix heat note](live-heat-obstruction18.md) supplies actual trace counterexamples to removing an arbitrary noncommuting connection while retaining a matrix potential. On one fixed Dirichlet interval, with an arbitrarily small fixed constant pure gauge connection \(a\sigma_y\), a family of smooth positive potentials gives

\[
\frac{Z_a^{(K)}(\beta)}{Z_0^{(K)}(\beta)}
\ge
\frac{e^{\beta(2Ka-a^2-\lambda_D)}}
{Z_D(\beta/2)+Z_D(\beta)}\longrightarrow\infty
\quad(K\to\infty).
\tag{18}
\]

The connection, its derivatives and curvature, fiber rank, domain, and temperature are fixed. The varying matrix potential is essential. This excludes a generic same-potential domination theorem with an error depending only on the connection; it leaves BFSS supersquare compatibility estimates open. The construction preserves actual invariant trace after explicit residual-charge extensions, so simply adding equivariance does not repair it.

Even a simpler operator-order inference for (2) fails. The appendix of [the distribution note](live-distribution-check18.md#partial-trace-order-counterexample) proves that
\(L\ge I\otimes A_{\rm fast}\ge0\) does not imply
\(\operatorname{Tr}_{\rm fast}e^{-\beta L}\le\operatorname{Tr}e^{-\beta A_{\rm fast}}I\).
For slow and fast dimensions two, put \(A_0=\operatorname{diag}(0,\lambda,0,\lambda)\) in the basis \(u0,u1,v0,v1\), and add \(T|a\rangle\langle a|\), where

\[
a=(0,\sqrt{1-s},-\sqrt s,0),\qquad 0<s<1.
\]

As \(T\to\infty\), the \(u\)-diagonal partial trace tends to

\[
1+s e^{-\beta s\lambda}>1+e^{-\beta\lambda}
\quad\text{if }\beta\lambda>1,\ s=(\beta\lambda)^{-1}.
\tag{19}
\]

Continuity gives a strict counterexample at finite \(T\). Disjoint copies coupled to the first \(M\) levels of a fixed scalar harmonic oscillator give partial-trace norm at least a constant times \(\sum_{n=1}^M1/n\), although the scalar fast heat trace stays fixed. Thus no dimension-independent partial-trace upper bound follows from those two form inequalities alone. This is a finite-matrix test of an inference, not the live differential operator.

The matrix heat note additionally gives a positive annihilation square with uniformly positive two-frequency precision whose two exact zero modes have partial-trace norm strictly greater than one. That result excludes a unit vacuum prefactor for a generic live annihilation lemma but permits a controlled correction. None of these counterexamples excludes the precise partial-trace strategy (2) after an actual bound with the correct representation content has been proved.

## Integration

The direct heat route cannot safely remove the live transport, straighten it into product fibers, or substitute a reference charged fast trace merely from the current pointwise oscillator spectrum. The exact representation leakage (10)–(15) is the new obstruction closest to the actual ordered Gaussian family. It persists even after all live block derivatives have been removed from the fast family, so it remains relevant to the parent's slower-remainder comparison.

The parent has now supplied the needed full bosonic change of frame and its coherent complete-child derivative comparison in the integrated [ordered live reference heat source](../work/ordered-live-reference-heat.md), together with the separate fermion dressing. The present checks explain why a direct raw-coordinate partial trace would not have justified its reference representation weights. They do not challenge that transformed comparison and are not needed as assumptions for it. This branch supplies the stated exact obstruction and validation evidence, not an additional heat theorem or a prescribed thermal limit.

## Validation

The [raw vacuum review](raw-vacuum-charge18.md) independently verified the physical block realization, the positive-curl matrices and proper complex normalization, the exponent eight in the overlap, the complete residual action, all representation coefficients, the exact angular scale, and the finite-cap estimates (C1)–(C5). The [distribution note](live-distribution-check18.md) separately checked the full two-orientation metric, the regular quotient example, and the finite-matrix partial-trace counterexample. The [matrix heat note](live-heat-obstruction18.md) includes independent analytic checks of its Dirichlet trace counterexample and positive annihilation-square diagnostic. The report and supporting notes passed local-link, paired-math-delimiter, unique-equation-tag, control-character, and whitespace checks. Numerical matrix evaluations were discovery checks only; every reported obstruction has an analytic proof.
