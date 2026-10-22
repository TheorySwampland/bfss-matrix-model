# SU(3) numerical physical cover

Date: 2026-10-22. Batch: 078. Status: an explicit invariant auxiliary numerical cover of the physical configuration space, with actual true-normal feet, a global denominator floor, derivative and localization constants, and numerical exceptional and inner-cutoff current budgets. The research [entry](../ENTRY.md) was read fully.

This fixes a new auxiliary cover for numerical capture. The analytic branch's already fixed reference Hamiltonian, penalty source, probe and deformation maps are unchanged. The [binary normal foot](su3-numerical-binary-normal-foot.md) and [regular normal foot](su3-numerical-regular-normal-foot.md) are the new geometric inputs. No abstract compactness-selected partition is assigned numerical constants.

## Fixed choice

Use homogeneous and inhomogeneous physical radii

\[
\rho=|X|,\qquad \bar\rho=(1+|X|^2)^{1/2},\qquad
\kappa(X)^2=\sum_{i<j}\|[X_i,X_j]_{\mathbb R}\|^2=2V(X).
\tag{1}
\]

The fixed parameters are

\[
\epsilon=2^{-12},\qquad a=\epsilon^2/8=2^{-27},
\qquad \zeta=2^{-100},\qquad R_{\rm geom}=2^{30},
\qquad R_0=2^{120}.
\tag{2}
\]

Here \(R_{\rm geom}\) is a geometric cover onset. The larger \(R_0\) is the selected physical inner cutoff, convenient for all exceptional current estimates below. Neither is a claimed final capture radius.

An explicit smooth switch is useful. Let \(h_0(v)=6v^5-15v^4+10v^3\) on \([0,1]\), extended by zero and one. Let \(k\) be the probability density proportional to \(\exp[-1/(1-64t^2)]\) on \(|t|<1/8\), extended by zero. Define

\[
H(s)=\int k(t)h_0\!\left(\frac43(s-t-1/8)\right)dt,
\qquad \theta(v)=H(v-1).
\tag{3}
\]

Then \(H\) is smooth, nondecreasing, zero on \(s\le0\), and one on \(s\ge1\). Positivity and normalization of \(k\) give
\[
0\le H\le1,\qquad |H'|\le3,\qquad |H''|\le12.
\]
No unevaluated normalization constant enters these bounds. Put
\[
\beta(s)=1-H(4s-3).
\]
Thus \(\beta=1\) through \(s=3/4\), vanishes for \(s\ge1\), and has first two ordinary derivative bounds 12 and 192. It is constant near zero. In particular it equals one on the entire fixed fast profile of each intrinsic embedding used in the preceding local notes.

## Actual foot domains

On the binary foot domain, write
\[
X=C+B+Y_b,\qquad r=|C|,\quad b=|B|,\quad d_b=|Y_b|.
\]
The binary note proves a unique smooth, gauge-equivariant foot on the open image of

\[
r>2^{20},\qquad b<\epsilon r,\qquad d_b<1.
\tag{4}
\]

The full child remains noncommuting and unrestricted except for the displayed relative cone. Its true normal condition contains \(C+B\). The ambient foot derivatives obey

\[
\|D(C,B,Y_b)\|\le2^{10},\qquad
\|D^2(C,B,Y_b)\|\le2^{25}/r.
\tag{5}
\]

Let \(A=\pi_r(X)\) be the unique nearest commuting tuple on the regular foot domain, and put \(d_r=|X-A|\), \(m_A=\min_{p<q}|\lambda_p(A)-\lambda_q(A)|\). The regular note proves that addition of every true normal vector of length below \(m_A/2\) gives its unique global nearest foot, including comparison with singular commuting tuples. On

\[
d_r\le m_A/8
\tag{6}
\]

the derivatives are \(\|D\pi_r\|\le4/3\), \(\|D^2\pi_r\|\le64/m_A\). Both foot maps are intrinsic ambient maps. No global eigenvalue labeling, spatial angular frame or finite flag count is introduced.

For either foot, normal stationarity and the conic slow manifold give the exact identities

\[
\rho^2=|C+B|^2+d_b^2=|A|^2+d_r^2,
\qquad \nabla d_j^2=2(X-\pi_jX),\qquad |\nabla d_j|=1\quad(d_j>0).
\tag{7}
\]

The binary radial identity uses \(\langle C+B,Y_b\rangle=0\). Its distance identity follows by differentiating the locally minimized flag objective. It does not require replacing the full child by a commuting tuple.

## Raw physical weight

On the binary domain define
\[
z_b=\frac{2b^2}{r^2+b^2},\qquad
\phi_b=1-\theta(z_b/a),\qquad u_b=\phi_b\beta(d_b).
\]
On the regular domain define
\[
z_p(A)=\frac{|\lambda_i(A)-\lambda_j(A)|^2}{|A|^2},
\qquad \phi_r(A)=\prod_{p=12,13,23}\theta(z_p(A)/a),
\qquad u_r=\phi_r(A)\beta(d_r).
\]
Finally set

\[
Q(X)=\kappa(X)^2/\rho^2,\qquad
\psi(X)=\theta(Q(X)/\zeta),\qquad
\mathbf u=(u_b,u_r,\psi),\qquad D=|\mathbf u|.
\tag{8}
\]

The first two raw weights are extended by zero outside their actual foot domains. These extensions are smooth for \(\rho>R_{\rm geom}\). Indeed \(\phi_b\ne0\) implies \(b<\epsilon r/2\), strictly inside (4), while \(\beta\) vanishes to every order at its fast boundary. For the regular weight, \(\phi_r\ne0\) implies \(m_A>\sqrt a|A|\). Together with \(d_r<1\), \(\rho>2^{30}\), this lies strictly inside (6). The support cannot approach a singular commuting foot or a focal boundary. The large-radius boundary of either foot domain is likewise outside these supports.

The product over all roots is symmetric and smooth on the regular stratum. The unique binary singleton is part of its intrinsic foot; no discontinuous choice of a smallest pair is made on physical space. On a labeled regular overlap its binary row is precisely the uniquely close-pair incidence among the three familiar labels.

## Numerical global denominator

The denominator floor follows from an elementary entrance argument at the actual potential gate. Suppose first

\[
\rho\ge2^{30},\qquad Q(X)<2\zeta.
\tag{9}
\]

Then \(\kappa/\rho<2^{-49}\). Diagonalize one spatial matrix of norm at least \(\rho/3\), and split off the extreme eigenvalue with the larger adjacent gap. The pinching computation in the [overlap note](su3-numerical-overlap-extraction.md), equations (30)–(31), gives a decomposition
\[
X=C_0+B_0+Y_0,
\quad r_0\ge\rho/4,
\quad s_0=|Y_0|\le5\kappa/\rho<2^{-46},
\quad \kappa_{B_0}\le\kappa+s_0^2\le2\kappa.
\]
Here only the pinching construction is used; the normal foot is supplied separately by the new geometric notes.

If \(b_0:=|B_0|\le\epsilon r_0/8\), the binary entrance theorem applies. It gives \(d_b\le s_0\), \(r\ge r_0-8s_0\), and \(b\le b_0+10s_0\). At (9), these imply \(b\le\epsilon r/4\). Consequently

\[
u_b(X)=1
\qquad\text{in this case}.
\tag{10}
\]

If \(b_0>\epsilon r_0/8\), then \(b_0>\epsilon\rho/32\). Diagonalize a child spatial component of norm at least \(b_0/3\). Its internal gap is at least \(\sqrt2b_0/3\), so its discarded inner tuple has norm at most \(3\sqrt2\kappa/b_0\). Together with \(Y_0\), this produces a commuting tuple \(A_0\) with

\[
|X-A_0|\le\frac{256\kappa}{\epsilon\rho}<2^{-29},
\qquad m_{A_0}\ge\epsilon\rho/32.
\tag{11}
\]

For the gap bound, the inner discarded tuple is much smaller than \(b_0/2\), and the retained internal gap is at least \(b_0\). The isolated outer component's original gap is at least \(\rho/(2\sqrt6)\); child conjugation only forms convex combinations of its two child eigenvalues and preserves that external lower bound. These observations prove (11) for the entire tuple, not only a selected scalar component.

The regular nearest-foot theorem now gives

\[
d_r<2^{-29},\qquad m_A\ge\epsilon\rho/64.
\tag{12}
\]

Put \(t=\phi_r(A)\). If \(t\ge1/2\), then \(u_r\ge1/2\), because \(\beta(d_r)=1\). If \(t<1/2\), at most one pair can have \(z_p<2a\): two such pairs would imply \(\sum_pz_p<12a<3\). For the unique close pair, \(A\) has binary child ratio below \(\epsilon/2\), with a fixed margin to that value. Pinching \(X=A+(X-A)\) by this pair gives a binary entrance with fast norm at most \(d_r\) and still satisfies the required child margin. The same holds along \(A+t'(X-A)\), \(0\le t'\le1\).

At the commuting endpoint, \(\phi_b(A)=1-\phi_r(A)>1/2\). The physical derivative estimate \(|D\phi_b|\le2^{32}/\rho\), proved below, and (12) give
\[
|\phi_b(X)-\phi_b(A)|<1/8.
\]
Both fast gates are one there. Thus \(u_b>3/8\). Combining the alternatives proves the actual low-potential floor

\[
Q<2\zeta,\quad \rho\ge2^{30}
\quad\Longrightarrow\quad u_b^2+u_r^2\ge1/8.
\tag{13}
\]

When \(Q\ge2\zeta\), the physical potential gate equals one. Hence everywhere in the exterior,

\[
\boxed{
D^2=u_b^2+u_r^2+\psi^2\ge1/8,
\qquad D\ge1/4,
\qquad \rho\ge R_{\rm geom}.
}
\tag{14}
\]

This is a global physical denominator statement. The nonsmooth component choices in the entrance proof establish coverage only; they do not define any of the smooth weights in (8).

## Derivative budget

Set \(\chi_j=u_j/D\), \(j=b,r,e\). These are smooth gauge- and rotation-invariant physical multipliers, and \(\sum_j\chi_j^2=1\).

Here are explicit bounds entering their derivative calculation. On the relevant support, each slow foot radius is at least \(\rho/2\). For a squared-norm ratio \(z\) on its transition \(a<z<2a\), the exact Rayleigh-quotient calculation gives
\[
|Dz|\le4\sqrt a/|S|,
\qquad \|D^2z\|_{\rm op}\le4/|S|^2.
\]
Using (3), the base switch therefore has gradient at most \(12/(\sqrt a|S|)\) and Hessian norm at most \(204/(a|S|^2)\). Compose this with (5). For the regular product use the same unique-transition calculation, the intrinsic root-orbit Hessian contribution from the overlap note, and \(\|D\pi_r\|\le2\), \(\|D^2\pi_r\|\le64/m_A\). The resulting common physical shape bounds are

\[
|D\phi_b|,|D\phi_r|\le2^{32}/\rho,
\qquad
\|D^2\phi_b\|_{\rm F},\|D^2\phi_r\|_{\rm F}
\le2^{70}/\rho^2.
\tag{15}
\]

For example, the binary Hessian before conversion to its Frobenius norm is bounded by \(2^{57}/\rho^2+2^{45}/\rho^2\). Converting in 72 ambient dimensions costs at most 72, so it fits (15). The regular bound is smaller. The estimates hold also in the zero extensions because their supports have the margins already proved.

For the fast gates, (7) gives \(|D\beta(d_j)|\le12\). Also
\[
D^2d_j=\frac{I-D\pi_j-\widehat n_j\widehat n_j^{\mathsf T}}{d_j}
\]
on the transition \(3/4<d_j<1\). The binary bound \(\|D\pi_b\|<2^8\), and the smaller regular bound, therefore give

\[
|D\beta(d_j)|\le12,
\qquad \|D^2\beta(d_j)\|_{\rm F}\le2^{20}.
\tag{16}
\]

No fast radius is differentiated at zero. The map \(\mathcal F(X)=([X_i,X_j])_{i<j}\) has \(\|D\mathcal F(X)\|\le2\rho\), \(\|D^2\mathcal F\|\le2\). Direct differentiation of \(Q=|\mathcal F|^2/\rho^2\) then gives, on \(\zeta<Q<2\zeta\),
\[
|DQ|\le8\sqrt\zeta,\qquad \|D^2Q\|_{\rm op}\le32.
\]
Thus the actual potential gate satisfies

\[
|D\psi|\le2^{55},\qquad
\|D^2\psi\|_{\rm op}\le2^{110},\qquad
\|D^2\psi\|_{\rm F}\le2^{117}.
\tag{17}
\]

The constants are finite despite the very narrow chosen potential plateau. The potential derivative is not assigned a false homogeneous \(\rho^{-1}\) bound.

The raw vector consequently obeys
\[
\|D\mathbf u\|_{\rm HS}\le2^{34}/\rho+2^{56},
\qquad
\|D^2\mathbf u\|_{\rm HS}\le2^{73}/\rho^2+2^{118}.
\]
Here the second norm sums output and both input indices. Products of a fast and a shape derivative are paid by Young's inequality. For normalization, use the exact formula
\[
D(\mathbf u/|\mathbf u|)
=D^{-1}(I-\chi\chi^t)D\mathbf u.
\]
The first and second operator derivatives of normalization are bounded by \(D^{-1}\) and \(6D^{-2}\), respectively. Equations (14)–(17) prove

\[
\boxed{
\left(\sum_j|D\chi_j|^2\right)^{1/2}
\le2^{40}/\rho+2^{60},
\qquad
\left(\sum_j\|D^2\chi_j\|_{\rm F}^2\right)^{1/2}
\le2^{90}/\rho^2+2^{124}.
}
\tag{18}
\]

The unrounded first estimate is \(2^{36}/\rho+2^{58}\), so the complete exterior gradient is in fact below \(2^{60}\) throughout \(\rho\ge2^{30}\). There is no multiplicity depending on an unspecified angular cover.

The derivative support can also be kept exactly. Split
\[
D\mathbf u_{\rm shape}=(\beta(d_b)D\phi_b,\beta(d_r)D\phi_r,0),
\qquad
D\mathbf u_{\rm fixed}=(\phi_bD\beta(d_b),\phi_rD\beta(d_r),D\psi).
\]
Apply the same matrix \(D^{-1}(I-\chi\chi^t)\) to these two columns separately. The first column has its homogeneous \(\rho^{-1}\) bound. The second is supported on the stated fast or potential transition and has a bounded, generally nondecaying coefficient. This exact decomposition is retained in the current budget; normalization does not turn a fixed-width derivative into a homogeneous one.

## Global core gluing and physical graph

Put \(g(X)=H(\bar\rho/R_0-1)\), \(s_0=\sin(\pi g/2)\), \(c_0=\cos(\pi g/2)\). The global four-component partition is

\[
\tau_c=c_0,\qquad
(\tau_b,\tau_r,\tau_e)=s_0(\chi_b,\chi_r,\chi_e).
\tag{19}
\]

The exterior factors are extended by zero where \(s_0=0\). Their construction is valid well before that transition starts. The resulting partition is smooth everywhere, equals the single core weight for \(\bar\rho\le R_0\), and satisfies \(\sum_{j=c,b,r,e}\tau_j^2=1\). Its new radial factors have gradient at most \(8/R_0\) and Hessian at most \(128/R_0^2\). Equations (18) and the product rule give the convenient global bounds

\[
\left(\sum_j|D\tau_j|^2\right)^{1/2}\le2^{62},
\qquad
\left(\sum_j\|D^2\tau_j\|_{\rm F}^2\right)^{1/2}\le2^{129}.
\tag{20}
\]

For every actual eigenvector \(H_3\psi=E\psi\), \(0\le E\le M\), the physical IMS identity therefore gives

\[
\boxed{
\sum_j\left(\|\tau_j\psi\|^2+q_{H_3}[\tau_j\psi]\right)
\le(M+2^{128})\|\psi\|^2.
}
\tag{21}
\]

The same bound holds memberwise and after summing a normalized charge orbit. This is a numerical physical localization budget. The binary retained graph may then use the already established coefficient four on its actual support. A numerical pure regular retained-form graph and any comparison of full coarse and fine currents remain separate if required by the final assembly.

## Exceptional support and current

Every derivative of a fast gate in (8) is on \(3/4<d_j<1\). For the binary chart, the accepted physical potential bound is \(V\ge17\bar\rho^2/100\). In the regular chart, exact commutation gives
\[
\kappa(A+n)\ge m_A|n|-|n|^2.
\]
Since \(m_A\ge\sqrt a|A|\) wherever \(\phi_r\ne0\), this proves \(V\ge2^{-32}\bar\rho^2\) on its fast gate. A potential-gate derivative has \(Q\ge\zeta\). More generally define the enlarged exceptional set

\[
\Omega_{\rm exc}=\{Q\ge\zeta/4\}.
\tag{22}
\]

It contains both fast collars and the entire potential gate at the stated radius. On this set

\[
V\ge c\bar\rho^2,
\qquad c=2^{-104}.
\tag{23}
\]

All nonradial physical cutoff-gradient columns on this set may be paid together. The unrounded derivative estimate following (18) gives their normalized collective gradient bound \(2^{60}\). This includes ordinary shape derivatives restricted to the exceptional set. Restriction here splits an already formed source norm; no derivative of the set's indicator is introduced.

Use the accepted [numerical transverse localization](su3-numerical-transverse-localization.md) with
\[
b=M+29,\qquad C_M=(8b+2)e^{4b/5}.
\]
The exact physical Clifford symbol contributes one half of the squared scalar gradient. Before extraction, and after any admitted normalized extraction with retained radius at most \(\bar\rho\), it yields

\[
\boxed{
\sum_j\|r_{j,+}^{2}F_{j,\rm exc}\|^2
\le2^{119}C_MR^4e^{-cR/5}\|\psi\|^2,
\qquad R\ge20/c.
}
\tag{24}
\]

Each physical column in (24) keeps its actual support \(\bar\rho\ge R\). The function \(t^4e^{-ct/5}\) decreases beyond the displayed onset. No derivative of an unknown source is taken.

With the complete-product degree-four dual norm \(2\cdot10^9<2^{31}\), the matched pair \((2qF,F)\), \(q^2=E\), gives

\[
\boxed{
|\mathfrak R_{\rm exc}|
\le\nu\mathcal E_{\rm sum}
+\frac{2^{181}(4M+1)C_M}{\nu}
R^4e^{-cR/5}\sum_I\|\zeta_I\|^2.
}
\tag{25}
\]

Charge words only permute the orbit with signs, so there is no additional orbit count. One fully numerical useful onset is

\[
R\ge\max\{2^{120},2^{112}(M+128)\}
\quad\Longrightarrow\quad
|\mathfrak R_{\rm exc}|
\le\tfrac1{64}\mathcal E_{\rm sum}
+\tfrac1{64}\sum_I\|\zeta_I\|^2.
\tag{26}
\]

Indeed \(R^4e^{-cR/5}\le(40/c)^4e^{-cR/10}\). For \(\nu=1/64\) and the same target mass loss, the required logarithm is below \(13M+700\), whereas \(c\,2^{112}(M+128)/10=25.6(M+128)\). The cover onset already exceeds \(20/c\).

The new radial gluing in (19) has the exact collective radial-gradient square \(|D(\pi g/2)|^2\le64/R_0^2\). Its charge source is supported in \(R_0\le\bar\rho\le2R_0\), so

\[
\sum_j\|r_{j,+}^{2}F_{j,\rm core}\|^2
\le2^{10}R_0^2\|\mathbf1_{\bar\rho\le2R_0}\psi\|^2.
\tag{27}
\]

The factor is \(\frac12\cdot64\cdot16=512<2^{10}\). Its matched current is bounded by

\[
|\mathfrak R_{\rm core}|
\le\nu_c\mathcal E_{\rm sum}
+\frac{2^{74}(4M+1)R_0^2}{\nu_c}
\sum_I\|\mathbf1_{\bar\rho\le2R_0}\zeta_I\|^2.
\tag{28}
\]

Thus the core coefficient is explicit: \(2^{74}R_0^2=2^{314}\). Equation (28) concerns the actual radial cutoff column; it does not assign core support to a later inverse output.

## Ordinary overlap placement

Outside (22), every active fast gate is one and the potential gate is zero. A nonconstant normalized shape weight requires both binary and regular raw weights to be present. On this support, \(m_A\ge\sqrt a|A|\ge2^{-14}\rho\), and \(\kappa\ge m_Ad_r-d_r^2\) gives \(d_r\le2^{-36}\). The binary foot can be continued along the segment to \(A\): its tuple changes by at most \(2^{10}d_r\), far below its child and fast support margins. At the commuting endpoint it is the isolated common eigenline, by the spectral overlap argument in the binary-foot note. Since the active binary child ratio is below \(\epsilon/\sqrt7<2\epsilon/5\), this continuation gives the literal common-inner bounds
\[
2^{-16}r\le\ell\le\epsilon r/2.
\]
For the upper bound it suffices that \(r\ge2^{29}\): the possible change \(2^{10}d_r\le2^{10}\) is smaller than the remaining \(\epsilon r/10\) margin. The lower bound follows from the regular minimum root gap and is weaker than \(\ell\ge2^{-14}r\). After the short flag transport, the complete child is within \(2^{12}d_r\) of that regular rank-two commuting tuple: the additional flag rotation is bounded by the binary projector derivative \(100/r\) times its child norm. Its actual inner normal coordinate is therefore also inside the fixed fast tube. Thus the original overlap estimates may use \(\delta_*=2^{-16}\). Both actual feet and all normalized weights are already globally fixed by (8), not independently chosen on each overlap.

There is a useful quantitative placement statement. Let \(\vartheta_j\) denote the normalized commuting-base weights built with the new switch (3). On a common regular overlap put \(\widetilde\vartheta_j=\vartheta_j\circ\pi_r\). At a commuting point, the actual normalized weights \(\chi_j\) agree with these pullbacks, and their full ambient first derivatives agree. In normal directions, the regular foot kills the derivative; the binary scalar depends only on the squared child and center norms, whose differentials at a diagonal tuple annihilate its inner off-diagonal normal directions. In tangent directions the two functions have identical restrictions.

The homogeneous part of (18), and the smaller pullback Hessian, therefore give by Taylor's theorem along \(A+t(X-A)\)

\[
\boxed{
|\chi_j-\widetilde\vartheta_j|
\le2^{93}d_r^2/\rho^2,
\qquad
|D\chi_j-D\widetilde\vartheta_j|
\le2^{94}d_r/\rho^2
\quad\text{on the ordinary overlap}.
}
\tag{29}
\]

The segment stays in the potential plateau: normality gives \(\kappa(A+n)\ge m_A|n|-|n|^2\), while \(\kappa(A+tn)\le t\kappa(A+n)+2|n|^2\). Here \(m_A\) is large and \(Q<\zeta/4\), so its entire segment has \(Q<\zeta\). The fast distances along it are also below \(3/4\). Thus no fixed-size potential or fast derivative has been replaced by a homogeneous Hessian in (29).

The normalized root moments give \(\|d_r\chi_{\rm fast}\|\le16\delta_*^{-1/2}R^{-1/2}\) in either complete scalar extraction on an annulus. Consequently the difference between the actual physical cutoff charge column and the shared pullback column costs at most

\[
2^{100}\delta_*^{-1}R^{-5/2}\|u\|
\tag{30}
\]

per active label. The ordinary undifferentiated placement difference has norm at most \(2^{100}\delta_*^{-2}R^{-3}\|u\|\), using \(\|d_r^2\chi_{\rm fast}\|\le32\delta_*^{-1}R^{-1}\) in (29). Restriction to (22) or its complement splits the coefficient norm only; the common input remains the same physical form vector. No discontinuous characteristic multiplier is inserted into that input. The complementary coefficient part on (22) is paid by (24)–(25). All these statements preserve the order of a physical multiplier before extraction. The normalization denominator generally depends on fast variables; it is not commuted through a fast projection.

The new base switch still has conservative common bounds \(G_1=2^{20}\), \(G_2=2^{40}\). Insert them in the parameterized [actual overlap source bound](su3-numerical-overlap-extraction.md), equation (27), and add (30). At \(R\ge2^{252}\), the common fine ordinary charge-source sum is bounded by

\[
\|\mathcal N_{R,\rm ordinary}u\|
\le2^{714}\left(R^{-5/2}\|u\|+R^{-3}q_{H_3}[u]^{1/2}\right).
\tag{31}
\]

Its corresponding source-current error is at most

\[
\nu\mathcal E_{N,\rm fine}
+\frac{2^{1520}(4M+1)}{\nu R}
\left(\|u\|^2+q_{H_3}[u]\right).
\tag{32}
\]

The onset is the literal previous local onset \(2^{60}\delta_*^{-12}\). A physical onset \(\bar\rho\ge2^{256}\) safely places its comparable outer annuli above it. Equations (31)–(32) refer to the charge-source comparison in the common scalar output, with the signed principal squared-partition cancellation retained. They do not assert that the full coarse and fine form graphs, or their whole current operators, differ by the same norm.

## Resulting scope

The auxiliary cover is now an actual global smooth physical partition with a proved denominator, fixed fast support, exact covariance, explicit derivatives, and the numerical physical graph budget (21). Its exceptional current has the onset (26), and its actual inner-cutoff current has the explicit core coefficient (28). The ordinary physical cutoff columns have been connected to the original common-fine source estimate through the scalar placement bound (29).

This removes the global normal-foot, unspecified-cover and denominator obligations from this numerical branch. It leaves the separate pure regular retained-form estimate, any full fine-form or projection-transition current needed by the chosen global assembly, and the final combination with the already fixed complete-product and compact-lift constants. No final capture radius, parent rank, or excited-state exclusion is inferred before those remaining operator estimates are supplied.
