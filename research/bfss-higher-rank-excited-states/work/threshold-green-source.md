# Threshold Green source

Date: 2026-10-12. Status: new physical test-source formula, conditional on the actual extraction, complementary reconstruction, and multipole filtration already derived in this unit; not independently reviewed. The positive internal SU(2) eigenfunction theorem supplies the Schwartz internal comparison vectors. The result identifies each successive threshold multipole by a convergent pairing with an actual BFSS source independent of the tested eigenfunction. It does not prove cancellation or produce an eigenvalue.


Subsequent result: [four fast dressing corrections](threshold-fast-dressing.md) preserve the coefficient and upgrade the growing test to an absolutely convergent ambient Hamiltonian-source pairing. The undressed cutoff formula below remains valid.

## Result

Fix an actual SU(3) eigenvalue $E>0$ in an exact superspin/color sector with $\kappa_3>6$. Let $\ell$ be a stage of the [threshold multipole filtration](threshold-multipole-filtration.md), and suppose the preceding admitted multipoles of $\psi$ vanish. Thus, with $b_\ell=\ell+5/2$,

$$
\rho^a\psi\in L^2\qquad(0\le a<b_\ell),
\qquad \rho=\langle X\rangle.
\tag{1}
$$

The same is true throughout its finite normalized-charge orbit. At the first admitted degree this hypothesis is automatic; a higher-degree test is asserted only on the preceding filtration kernel. Fix one physical charge $Q=Q_\alpha$, so that $Q^2=H_3$, and first restrict to

$$
Q\psi=\lambda\psi,\qquad \lambda=s\sqrt E,\qquad s\in\{+1,-1\}.
\tag{2}
$$

This causes no loss: on the energy-$E$ eigenspace the projections $(1+sQ/\sqrt E)/2$ preserve the filtration and sum to the identity.

For an admitted normalized degree-$\ell$ harmonic test with the matching active charge sign, construct below a polynomial slow comparison section $h$, its actual physical lift $\Phi=L^*h$, and the sources

$$
W_h=(Q-\lambda)\Phi,
\qquad V_h=(H_3-E)\Phi=(Q+\lambda)W_h.
\tag{3}
$$

Here $L$ is a physical covariant extraction with the exact slice density and compact fast cutoff included. Neither $\Phi$ nor its sources need be globally square integrable. All three are well-defined smooth physical fields, and their restriction to a bounded slow radius has compact ambient support.

Use an outer cutoff $\chi_R=\chi(|y|/R)$, equal to one for $|y|\le R$ and zero for $|y|\ge2R$, constant on each entire fast fiber. Let $c_h(\psi)$ be the scalar degree-$\ell$ coefficient paired against that normalized test, with the normalization

$$
\widetilde u_\ell(y)
=\eta(|y|)|y|^{-\ell-7}c_\ell(\widehat y)+\mathcal R_\ell(y),
\qquad \langle y\rangle^{\ell+3-\varepsilon}\mathcal R_\ell\in L^2,
\quad 0<\varepsilon<\frac12,
\tag{4}
$$

in the smooth charge frame of the filtration. If the normalized test is $Y_h$, then $c_h$ means the angular/internal inner product of $Y_h$ with $c_\ell$. The inner product throughout this note is conjugate-linear in its first argument.

The source formula is

$$
\boxed{
\begin{aligned}
c_h(\psi)
&=-\frac{4\lambda}{2\ell+7}\,\mathcal I_h(\psi),
&\mathcal I_h(\psi)&=\lim_{R\to\infty}\langle\chi_RW_h,\psi\rangle,\\
c_h(\psi)
&=-\frac2{2\ell+7}\,\mathcal G_h(\psi),
&\mathcal G_h(\psi)&=\lim_{R\to\infty}\langle\chi_RV_h,\psi\rangle
=2\lambda\mathcal I_h(\psi).
\end{aligned}
}
\tag{5}
$$

Both limits exist and are independent of the displayed radial cutoff profile. For any $0<\varepsilon<1/2$, set $a=\ell+5/2-\varepsilon$ and let $\mathcal N_a(\psi)$ denote the finite actual weighted eigenfunction and complementary norms used below. Then

$$
\boxed{
\begin{aligned}
|\mathcal I_h(\psi)-\langle\chi_RW_h,\psi\rangle|
&\le C_{h,a}R^{-1/2+\varepsilon}\mathcal N_a(\psi),\\
|\mathcal G_h(\psi)-\langle\chi_RV_h,\psi\rangle|
&\le C_{h,a,E}R^{-1/2+\varepsilon}\mathcal N_a(\psi).
\end{aligned}
}
\tag{6}
$$

The first pairing is absolutely convergent after fast-fiber contraction, equivalently in the retained/complementary weighted duality. The second is an actual cutoff pairing of the differential source $(H_3-E)\Phi$. No absolute-integrability claim for its pointwise product over all ambient coordinates is needed or made.

The value is unchanged by the inner, internal-tube, or compact fast cutoffs used to implement the same asymptotically normalized covariant section. More general changes of section require the boundary comparison stated below. Arbitrary phases or arbitrary extractions do not have numerically identical coefficients without an accompanying identification of their test basis.

## Polynomial comparison

Use the finite complete internal energy-$E$ fiber and the smooth recoupling $U_E(p)$ from [threshold channel decay](threshold-channel-decay.md#smooth-positive-energy-recoupling). Write $S=S_\alpha$ for the matching physical SU(2)-plus-center charge and $a_\alpha$ for the constant internal active Clifford generator in that frame. Thus

$$
U_E^*S U_E=\sqrt{E+|p|^2/2}\,a_\alpha,
\qquad U_E(0)=I.
\tag{7}
$$

Choose an admitted harmonic polynomial

$$
h_0(y)=|y|^\ell Y_h(\widehat y),
\qquad -\Delta_yh_0=0,
\qquad a_\alpha h_0=s h_0.
\tag{8}
$$

The angular/internal coefficient $Y_h$ has norm one. All of its internal functions are Schwartz by [positive SU(2) eigenfunction decay](su2-positive-eigenfunction-decay.md). In particular every fixed internal differential, multiplication, and charge seminorm needed for the physical lift is finite.

Define

$$
h=U_E(D_y)h_0
\tag{9}
$$

by multiplying the Fourier transform of $h_0$, a distribution supported at $p=0$, by the smooth matrix $U_E(p)$. Only its Taylor polynomial through order $\ell$ enters. Consequently $h$ is a polynomial in $y$ of degree at most $\ell$, its leading homogeneous term is $h_0$, and every coefficient is an internal Schwartz vector. Since $U_E$ commutes with $t=|p|^2/2$, one has $t\widehat h=0$. The identity $\sqrt{E+t}-\sqrt E=t\,b_E(t)$ and (7) give the exact polynomial identities

$$
\boxed{Kh=Eh,\qquad Sh=\lambda h,\qquad K=H_2-\Delta_y/2.}
\tag{10}
$$

The admitted test also lies in the exact channel superspin/color projection in the distributional sense. Thus testing against $h$ automatically selects the internal energy-$E$, exact-sector block. Formula (9) is essential: replacing $h$ by its leading polynomial $h_0$ would generally lose the exact first-order identity in (10).

The lift $\Phi=L^*h$ includes a fixed inner radial cutoff, an internal tube cutoff, a compact fast cutoff, and the physical density reconstruction. These do not alter its exterior polynomial comparison. For the internal cutoff, its nonconstant region has $|B|\asymp |y|$, where every internal coefficient of $h$ and its derivatives has arbitrary polynomial decay. For the fast cutoff, every prescribed inverse power follows from the finite-order oscillator bounds, choosing the section orders before fixing the tube. These facts also apply after the finite number of physical derivatives used in (3). Hence all such boundary terms are compact or have arbitrarily small annular norms. No internal compact-support assumption is being imposed on an eigenstate.

For any prescribed finite number of orders, only one sufficiently small tube and finitely many section derivatives and oscillator moments are needed. There is no all-order fixed-tube hypothesis.

## Actual source estimate

In the interior of the lift, let $P_f=JJ^*$ be the isometric fast-line projection, and write the physical charge blocks as

$$
J^*QJ=A,\qquad (1-P_f)QJ=B.
$$

Here $B$ denotes a charge block, not the internal matrix coordinate. The actual retained estimate in [covariant channel diagonal form](covariant-channel-diagonal-form.md) gives

$$
\begin{aligned}
\|(A-S)f\|
&\le CR^{-3}\bigl(\|\mathcal C(B_{\mathrm{int}})f\|+\|\nabla_{B_{\mathrm{int}},y}f\|\bigr)
+CR^{-5/2}\|f\|,\\
\|Bf\|
&\le C R^{-3/2}\bigl(\|\mathcal C(B_{\mathrm{int}})f\|+\|\nabla_{B_{\mathrm{int}},y}f\|\bigr)
+CR^{-1}\|f\|.
\end{aligned}
\tag{11}
$$

The estimates are applied on $R<|y|<2R$, with compatible slightly larger annuli. For the fixed polynomial $h$, its $L^2$ norm and every displayed internal graph norm are $O(R^{\ell+9/2})$; center derivatives have a smaller power. Equation (10) cancels the full slow charge in $W_h$. Applying (11), including the already controlled cutoff terms, proves

$$
\boxed{
\|\mathbf1_RP_fW_h\|\le C_hR^{\ell+2},
\qquad
\|\mathbf1_R(1-P_f)W_h\|\le C_hR^{\ell+7/2}.
}
\tag{12}
$$

An enlarged cutoff can be used for the split of the actual eigenfunction, equal to one on the source support. Differences on its conic boundary have every needed weight by the reconstruction theorem, and the test's internal/fast tails have the bounds just described. Hence (12) can be paired with one consistent physical split

$$
\tau\psi=Jf+g_\perp,
\qquad
\|r^af\|+\|r^{a+3/2}g_\perp\|<\infty,
\qquad r=\langle y\rangle,
\tag{13}
$$

from [actual complement reconstruction](threshold-complement-reconstruction.md). These are bounds for the actual $g_\perp$, including the localized eigenfunction source, rather than for a Schur minimizer alone.

For dyadic $R$, retained and complementary source pairings are each bounded by

$$
C_hR^{\ell+2-a}
\left(\|\mathbf1_Rr^af\|+\|\mathbf1_Rr^{a+3/2}g_\perp\|\right).
\tag{14}
$$

Taking $a=\ell+5/2-\varepsilon$ makes $\ell+2-a=-1/2+\varepsilon<0$. Cauchy--Schwarz over dyadic annuli proves absolute summability and the first estimate in (6). Orthogonality eliminates the retained/complementary cross terms after fast-fiber contraction. It does not assert that those cross terms are pointwise zero before that contraction; this is why the type of convergence is specified explicitly.

## Cutoff adjoint identity

The actual charge defect is $F=SL-LQ$. For every compactly supported slow test $k$,

$$
\langle k,F\psi\rangle
=\langle L^*Sk-QL^*k,\psi\rangle.
\tag{15}
$$

Use $k=\chi_Rh$. Since $L^*\chi_R=\chi_RL^*$, (10) gives the exact identity

$$
\langle\chi_Rh,F\psi\rangle
=-\langle\chi_RW_h,\psi\rangle
+\left\langle
\bigl(L^*[S,\chi_R]-[Q,\chi_R]L^*\bigr)h,\psi
\right\rangle.
\tag{16}
$$

There is a small physical principal-symbol discrepancy in the last term, not an order-$R^{-1}$ error. In the intrinsic slice, the largest slow derivative remainder is the longitudinal $R^{-3/2}t\,\partial_{B_{\mathrm{int}},y}$ class. Commuting with $\chi_R$ replaces the derivative by $O(R^{-1})$, giving a fast-ket norm $O(R^{-5/2})$. Its retained diagonal vanishes by fast fermion parity; the retained slow derivative correction instead has coefficient $O(R^{-3})$ and commutator $O(R^{-4})$. These are the derivative classes used in (11), as also recorded in [the signed defect calculation](high-superspin-first-moment.md#three-half-power-residual). Zeroth-order terms commute with $\chi_R$. Thus, on a normalized fast ket,

$$
\|[Q,\chi_R]J-J[S,\chi_R]\|\le CR^{-5/2},
\qquad
\|J^*[Q,\chi_R]J-[S,\chi_R]\|\le CR^{-4}.
\tag{17}
$$

The first estimate alone bounds the error in (16) by

$$
C_hR^{\ell+2-a}\|\mathbf1_R\rho^a\psi\|\longrightarrow0.
\tag{18}
$$

Every equality first uses a compact physical form-domain test. There is no integration by parts against an uncut growing section. Meanwhile $r^{a+5/2}F\psi\in L^2$ by the actual residual theorem, so $\langle h,F\psi\rangle$ is absolutely convergent: $a+5/2=\ell+5-\varepsilon>\ell+9/2$. Passing to the limit proves

$$
\boxed{\langle h,F\psi\rangle=-\mathcal I_h(\psi).}
\tag{19}
$$

## Multipole normalization

Let $g_E$ be the regularized threshold source of the filtration and $\widetilde g_E=U_E^*g_E$. Its harmonic moment against the chosen test is

$$
M_h(\psi)=\int_{\mathbb R^9}\langle h_0(y),\widetilde g_E(y)\rangle\,dy
=\langle h,g_E\rangle.
\tag{20}
$$

The source weight $\ell+5-\varepsilon$ proves absolute convergence. The equality can equivalently be checked using the finite Fourier jet at zero, so applying $U_E$ to a growing polynomial causes no unproved operator-domain extension.

The exact two-charge identity, using this one fixed charge, is

$$
(K-E)L\psi=SF\psi+FQ\psi
=SF\psi+\lambda F\psi.
\tag{21}
$$

Because $(1+K)^{-1}h=(1+E)^{-1}h$ and $Sh=\lambda h$, testing its bounded regularization gives

$$
M_h(\psi)
=\frac{2\lambda}{1+E}\langle h,F\psi\rangle
=-\frac{2\lambda}{1+E}\mathcal I_h(\psi).
\tag{22}
$$

The test is already in the internal energy-$E$, exact-sector block, so insertion of those projections does not change the pairing. The integration by parts in $S$ is justified by the same source weight; alternatively all equalities are finite Fourier-jet identities at $p=0$.

The dimension-nine radial inverse normalization is

$$
c_h(\psi)=\frac{2(1+E)}{2\ell+7}M_h(\psi).
\tag{23}
$$

Equations (22)--(23) prove the first line of (5), including its sign and constant. In particular the source functional determines the actual coefficient, rather than merely characterizing its zero set.

## Hamiltonian Green pairing

Since $\chi_RW_h$ is a compact physical domain test and $Q\psi=\lambda\psi$,

$$
\langle\chi_RV_h,\psi\rangle
=2\lambda\langle\chi_RW_h,\psi\rangle
-\langle[Q,\chi_R]W_h,\psi\rangle.
\tag{24}
$$

The diagonal blocks of the bounded multiplier $[Q,\chi_R]$ have norm $O(R^{-1})$. Its off-diagonal blocks relative to $P_f$ have norm $O(R^{-5/2})$, by the first estimate in (17) and its adjoint. Applying (12)--(13), the retained/retained term, complementary/complementary term, and larger cross term in the last pairing are all bounded by

$$
C_hR^{\ell+1-a}
\left(\|\mathbf1_Rr^af\|+\|\mathbf1_Rr^{a+3/2}g_\perp\|\right).
\tag{25}
$$

For the chosen $a$, this power is $-3/2+\varepsilon<0$. The other cross term is smaller. Hence the last term of (24) tends to zero, proving the second line of (5); (6) follows from (14) and (25).

This proves convergence for the actual differential expression $V_h=(H_3-E)\Phi$, not merely a definition that renames the regularized channel residual. It also shows why an undressed Hamiltonian source can be used with a controlled radial cutoff even though its crude absolute weighted norm is inadequate. The first-order factorization supplies the cancellation before the limit is taken. No complementary Hamiltonian inverse or asymptotic Schur minimizer is used to define the test.

Self-adjointness does not set (5) to zero. The comparison section $\Phi$ grows polynomially and is not in the global operator domain. For the legitimate test $\chi_R\Phi$, the identity is instead

$$
0=\langle(H_3-E)(\chi_R\Phi),\psi\rangle
=\langle\chi_RV_h,\psi\rangle
+\langle[H_3,\chi_R]\Phi,\psi\rangle.
\tag{26}
$$

The second term has exactly the nonzero threshold flux when $c_h\ne0$. Dropping it would assume the desired cancellation.

## Choice of lift

Suppose a second comparison $\Phi'$ has the same asymptotic test identification. Put $\delta\Phi=\Phi'-\Phi$. The elementary compact-cutoff identity gives

$$
\lim_R\langle\chi_R(Q-\lambda)\delta\Phi,\psi\rangle
=-\lim_R\langle[Q,\chi_R]\delta\Phi,\psi\rangle,
\tag{27}
$$

whenever the limits exist. Therefore the coefficient pairing is unchanged for every change of lift with vanishing right-hand boundary pairing and the source bounds needed above. This is the precise invariant equivalence class of comparison sections.

In particular it covers compact changes and changes with arbitrarily decaying annular norms. Inner radial cutoff changes are compact. Internal-tube cutoff changes have this decay because the coefficients of $h$ are internal Schwartz vectors and the changed region has $|B_{\mathrm{int}}|\asymp r$. Changes of the compact fast cutoff have every prescribed decay by the oscillator moments. Thus all these implementation choices give the same numerical value without any assumption on the unknown coefficient.

A simple sufficient condition for a further change is

$$
\|\mathbf1_R\delta\Phi\|=O(R^{\ell+7/2-\delta})
\quad\text{for some }\delta>0,
\tag{28}
$$

with the corresponding finite derivative bounds for its sources. Choosing $\varepsilon<\delta$ in (1), the boundary in (27) is $O(R^{-\delta+\varepsilon})$. This criterion is sufficient rather than necessary; a favorable retained/complementary split can allow weaker bounds. For a different normalized fast section, such a comparison or a sharper block comparison must actually be supplied. The result does not identify arbitrary extraction conventions by fiat.

## Scope

For every stage, the polynomial test and its sources depend on $E$, the internal energy-$E$ functions, the chosen admitted harmonic basis, and the physical channel construction. They do not depend on the particular SU(3) eigenfunction being tested. Formula (6) also makes (5) a finite-radius coefficient test with a proved truncation bound, once that eigenfunction is available. The two signs in (2), and a basis of matching admitted harmonics, recover the full multipole map.

The new statement is a convergent physical Green-source representation of the undetermined dynamical matrices in the filtration. It supplies neither a sign nor a vanishing theorem for those pairings. In particular the earlier Clifford-compatible nonzero multipole examples are not contradicted, and the higher-rank unbounded positive point-spectrum assertion remains unresolved.
