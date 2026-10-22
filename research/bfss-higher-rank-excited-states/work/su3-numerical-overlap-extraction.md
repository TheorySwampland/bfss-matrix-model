# SU(3) numerical overlap extraction

Date: 2026-10-22. Batch: 077. Status: explicit comparison of the actual nested and direct scalar extractions on a valid binary/regular overlap, an explicit shared-cutoff charge-source budget, and its degree-four current bound. A normalized commuting-base partition is specified numerically. A global physical normal-foot cover is not asserted. The research [entry](../ENTRY.md) was read fully.

The three preceding batch-077 notes remain unchanged. The actual maps are the true-normal embeddings of [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), with their prescribed phase, physical gauge reconstruction, exact density and fixed even fast cut. The [regular chart comparison](regular-chart-graph-comparison.md) supplies the qualitative task being evaluated here; its unspecified overlap constant is not used as a numerical input.

## Local result

Write the common commuting base as \(A=C+B_0\), where \(C\) is the binary scalar center and \(B_0\) is the diagonal traceless pair. Put \(r=|C|\), \(\ell=|B_0|\), \(\epsilon=2^{-12}\). On one labeled valid overlap with a common padded coordinate patch, assume

\[
R<r<5R,\qquad
\delta r\le\ell\le\epsilon r/2,\qquad
0<\delta\le\epsilon/2,\qquad
R\ge R_\delta:=2^{60}\delta^{-12}.
\tag{1}
\]

The nested inner and outer fast coordinates satisfy \(|Z|,|Y|<3/4\). Their kernels are extended by zero in a slightly larger common tube. The original fast profiles equal one through radius \(1/2\), vanish at \(3/4\), and have gradient at most 20. The direct profile uses the same convention on its complete fast radius. Differences between these actual profiles are estimated below.

Let \(L_{\rm n}=(J_3J_2)^*\) and \(L_{\rm d}=J_{111}^*\) be the intrinsic physical extractions, transported to the same eighteen-dimensional Cartan coordinate and retained Clifford space. For every physical charge-form input \(u\) supported in the padded overlap,

\[
\boxed{
\|(L_{\rm n}-L_{\rm d})u\|
\le C_\delta\left(R^{-3/2}\|u\|+R^{-2}q_{H_3}[u]^{1/2}\right),
\qquad C_\delta=2^{150}\delta^{-30}.
}
\tag{2}
\]

The constants are intentionally loose but numerical. Both maps in (2) retain their actual coordinate pullback and phase. Equation (2) is not a norm estimate on unrestricted physical \(L^2\): its derivative term is necessary.

For the explicit four-label base partition constructed below, the actual common-cutoff charge-source sum \(\mathcal N_R\), defined in (25), satisfies

\[
\boxed{
\|\mathcal N_Ru\|
\le 2^{200}\delta^{-32}
\left(R^{-5/2}\|u\|+R^{-3}q_{H_3}[u]^{1/2}\right).
}
\tag{3}
\]

Its contribution to the bounded degree-four current, for an actual charge component \(q^2=E\le M\), consequently obeys

\[
\boxed{
|\mathfrak R_{N,\mathrm{cut}}|
\le \nu\mathcal E_{N,\mathrm{fine}}
+\frac{2^{480}\delta^{-64}(4M+1)}{\nu R}
\left(\|u\|^2+q_{H_3}[u]\right),\qquad \nu>0.
}
\tag{4}
\]

The current truncation parameter \(N\) does not enter the constant. This is the shared-cutoff source contribution on the stated overlap, not a bound for every separate coarse current or for an unspecified global cover.

## Moving-base normal transition

Use real trace-orthonormal color coordinates. The bracket inequality is \(\|[U,V]_{\mathbb R}\|\le\sqrt2\|U\|\|V\|\). All root gaps of \(A\) exceed \(m:=\delta r\), and \(|A|\le2r\). Set \(z=|Z|\), \(y=|Y|\), \(s=z+y\), and \(X=A+Z+Y\). The inner variable is normal at \(B_0\); the outer variable is normal at the actual noncommuting block \(C+B_0+Z\).

For an off-diagonal gauge parameter \(\xi\), put

\[
X_\xi=e^{\operatorname{ad}\xi}X,\qquad
A_\xi=P_{\mathfrak t}X_\xi,\qquad
F(\xi)=L_{A_\xi}^*P_{\mathfrak n}X_\xi.
\tag{5}
\]

The equation \(F(\xi)=0\) is the actual normal equation at the resulting diagonal base \(A_\xi\). A fixed-\(A\) Coulomb slice is not substituted. Inner and outer normality imply
\[
F(0)=-L_Z^*Y,
\qquad |F(0)|\le\sqrt2zy.
\]
With \(S_A=L_A^*L_A\ge m^2\), direct differentiation gives
\[
\|DF(0)+S_A\|\le2s(|A|+s),\qquad
\|DF(\xi)-DF(0)\|
\le8\sqrt2|\xi|(|A|+s)^2.
\]
The fixed-point map obtained with \(S_A^{-1}\) is a contraction, with constant at most \(3/8\), on \(|\xi|\le2\sqrt2zy/m^2\). At the smaller onset \(r\ge2^{30}\delta^{-4}\), it gives

\[
\boxed{
|\xi|\le\frac{3zy}{\delta^2r^2},\qquad
|X_\xi-X|\le\frac{16zy}{\delta^2r},\qquad
|A'-A|\le\frac{5zys}{\delta^2r^2},
\quad A'=A_\xi.
}
\tag{6}
\]

The last bound uses \(P_{\mathfrak t}[\xi,A]=0\). Thus the first Cartan displacement comes from \([\xi,Z+Y]\) and the quadratic gauge remainder. The initial normal defect is bilinear in the inner and outer fast variables. In particular there is no fixed linear shear between these two true-normal descriptions.

To give the coordinate derivative constants, use polar transport on local root patches with projector distance at most \(1/4\). Derivatives of the normal projector and of the polar inverse square root give the following conservative frame bounds:

\[
\begin{array}{c|cc}
&\|DE\|&\|D^2E\|\\ \hline
\text{inner root frame}&16/m&128/m^2\\
\text{actual outer frame }T_{C+B}^{C}E_C&64/r&2048/r^2\\
\text{direct root frame}&128/m&4096/m^2.
\end{array}
\tag{7}
\]

For the outer row one may use \(\|D\Pi\|\le3/r\), \(\|D^2\Pi\|\le32/r^2\) in the polar formula. The root rows follow by differentiating \(I-\widehat d\widehat d^{,t}\), with \(|d|\ge m\), and the same formula. Twice these bounds are allowed along the short displaced base segment. The original outer scalar-center transport is retained; no new vacuum trivialization is substituted.

Let \(v=(\zeta,\eta)\) be the 48 orthonormal fast coordinates, and let \(E(A)\) be the direct normal frame agreeing with the nested frame at \(Z=0\). Then
\[
X=A+E(A)v+e,
\qquad |e|\le64zy/r,
\qquad \|De\|\le128s/r.
\]
Here \(e=[E_{\rm ext}(A,Z)-E_{\rm ext}(A,0)]\eta\); its slow derivative uses the mixed second derivative in (7). Implicit differentiation of (5), retaining its bilinear initial defect, gives
\[
|d\xi|\le\frac7{m^2}(y|dZ|+z|dY|)
+\frac{146zy}{\delta^4r^3}|dA|.
\]
Together with \(|dZ|\le|d\zeta|+16z|dA|/m\) and \(|dY|\le|d\eta|+64y(|dA|+|dZ|)/r\), this implies \(\|D\xi\|\le32s/(\delta^2r^2)\). The actual transition \(\Phi(A,v)=(A',v')\) consequently satisfies

\[
\boxed{
|\Phi-\mathrm{id}|\le64\delta^{-2}s^2/r,
\qquad
\|D\Phi-I\|\le2^{16}\delta^{-4}s/r.
}
\tag{8}
\]

For completeness, the fast-coordinate identity used to get (8) is
\[
v'-v=E(A')^*(e+P_{\mathfrak n}(X_\xi-X))
+(E(A')^*E(A)-I)v.
\]
Differentiate this identity after subtracting the identity map. The preceding bounds give \(\|D(X_\xi-X)\|\le256s/(\delta^2r)\) and \(\|D(A'-A)\|\le128s^2/m^2\); (7) then gives the displayed bound without a second derivative of an unknown input.

On the common convex padded patch, set \(\Phi_t=\mathrm{id}+t(\Phi-\mathrm{id})\). At \(r\ge2^{30}\delta^{-4}\), the derivative error is at most \(2^{-13}\). The Lipschitz segment estimate gives injectivity, and in dimension 66, or even 72,

\[
\|D\Phi_t^{-1}\|<2,
\qquad \tfrac12<|\det D\Phi_t|<2,
\qquad 0\le t\le1.
\tag{9}
\]

These are the intermediate changes of variables needed for the extraction bra. The patch qualification is retained; no count or derivative budget for an unconstructed global patch cover is included.

## Exact density and physical gradient

The endpoint quotient Jacobian is exactly

\[
\operatorname{Jac}\Phi
=\frac{j_2(A,Z)j_3(A+Z,Y)}{j_{\rm d}(A',q')}.
\tag{10}
\]

The gauge-coordinate change preserves Haar measure. The SU(2) density and binary Schur determinant give respectively
\[
|\log(j_2/j_{2,0})|\le2z^2/\ell^2,
\quad |\log(j_3/j_{3,0})|\le12y^2/r^2,
\quad |\log(j_{3,0}(A+Z)/j_{3,0}(A))|\le4z^2/r^2.
\]
For the last inequality, \(j_{3,0}=\det_{\mathbb C}S\). The scalar part of \(S\) changes by \(z^2/2\), while \(d\cdot B_0\) and \(d\cdot Z\) are orthogonal in color, so the determinant has no linear term in \(Z\).

For the direct chart,
\[
j_{\rm d}=\det\mathsf H,
\qquad \mathsf H=S^{1/2}+\mathcal A_\ell-C_\ell\mathcal A_0.
\]
Root-color orthogonality gives \(\operatorname{tr}(S^{-1/2}\mathcal A_\ell)=0\). Since the two relative perturbations have norms at most \(\sqrt2|q'|/m'\) and \(2|q'|^2/(m')^2\), the logarithmic determinant series yields
\[
|\log(j_{\rm d}/j_0(A'))|\le32|q'|^2/(m')^2.
\]
Here \(m'\ge m/2\), \(|q'|\le2s\), and \(|\log j_0(A')-\log j_0(A)|\le20|A'-A|/m\). At the commuting base the leading product densities agree exactly. Combining these estimates proves

\[
|\log\operatorname{Jac}\Phi|
\le1024s^2/(\delta^2r^2),
\qquad
|\sqrt{\operatorname{Jac}\Phi}-1|
\le1024s^2/(\delta^2r^2).
\tag{11}
\]

Both actual slice differentials in the slow and fast coordinate metric have norm at most two. Their full first density derivatives satisfy

\[
\|DX_{\rm n}\|,\|DX_{\rm d}\|\le2,
\qquad
|d\log j_{\rm n}|+|d\log j_{\rm d}|
\le2^{20}\delta^{-4}/r.
\tag{12}
\]

For the nested density use the exact SU(2) contribution \(4/m\) and the pulled-back binary contribution \(32/r\). For the direct density, \(\|\mathsf H^{-1}\|\le2/m\) and \(\|D_{\rm fast}\mathsf H\|,\|D_{\rm slow}\mathsf H\|\le3\). The slow estimate uses \(\|DS^{1/2}\|\le2\); all its remaining terms are bounded by \(512|q'|/m+2056|q'|^2/m^2\). Six determinant factors then give the weaker sufficient bound \(|d\log j_{\rm d}|\le128/m\), well within (12).

Let \(\widetilde u\) be the flat-coordinate representative of the actual physical input. Half-density differentiation, (12), \(\rho\le6R\), and the actual SU(3) bound \(\|V_F\|\le168R\) imply

\[
\begin{aligned}
\|\nabla\widetilde u\|
&\le2\|\nabla_Xu\|+2^{20}\delta^{-4}R^{-1}\|u\|\\
&\le64\left(q_{H_3}[u]^{1/2}+\sqrt R\|u\|\right).
\end{aligned}
\tag{13}
\]

Indeed \(\|\nabla_Xu\|^2\le2q_{H_3}[u]+336R\|u\|^2\), and (1) pays the small density term. This is a physical form estimate on an actual input. It does not assume that its kinetic energy is bounded by \(H_3\) without the stated radius loss.

## Kernel estimate

At \(Z=0\), the nested uncut line is exactly the direct product of the three scalar root lines. This includes the positive-overlap fermion phase: the actual outer covariant line at a commuting child is that product, and every root factor is even. In true-normal coordinates the linear normal identification is the identity. The common root frequencies lie between \(\delta R\) and \(10R\).

Let \(t=|v|=(z^2+y^2)^{1/2}\), so \(s\le\sqrt2t\). For the intermediate maps of (9), the root gaps stay above \(\delta R/2\), the frequencies stay below \(12R\), and the fast displacement is small relative to \(t\). A convenient normalized comparison Gaussian in 48 variables is
\[
h_R(v)=\left(\frac{\delta R}{16\pi}\right)^{12}
\exp(-\delta Rt^2/32).
\]
The determinant prefactor, the actual cut normalization and the short coordinate displacement give the pointwise envelope

\[
\begin{aligned}
|\chi_t|&\le2^{100}\delta^{-12}h_R,\\
|\nabla_v\chi_t|&\le2^{100}\delta^{-12}(24Rt+40)h_R,\\
|\nabla_A\chi_t|&\le2^{112}\delta^{-14}R^{-1}(1+Rt^2)h_R.
\end{aligned}
\tag{14}
\]

These are finite-fiber column norms. For the first line, the ratio of the maximal Gaussian prefactor to that of \(h_R\) is at most \((192/\delta)^{12}<2^{96}\delta^{-12}\). The remaining factor allows the cut normalization and displaced base. The second line differentiates the scalar Gaussian and its profile. The third follows by differentiating the root frequencies and their parallel fermion sections: \(|d\omega|\le2\), the summed root-section derivative is at most \(24/(\delta R)\), and the determinant derivative has 48 real factors. The allowance \(2^{12}\delta^{-2}\) also covers the actual cut normalization and the covariant normal-frame first derivatives. Thus (14) does not invoke unspecified higher oscillator constants.

The elementary Gaussian moments are

\[
\|t h_R\|\le20(\delta R)^{-1/2},\quad
\|t^2h_R\|\le400(\delta R)^{-1},\quad
\|t^3h_R\|\le8000(\delta R)^{-3/2},\quad
\|t^4h_R\|\le2^{18}(\delta R)^{-2}.
\tag{15}
\]

For example \(\langle t^{2k}\rangle=\prod_{j=0}^{k-1}(48+2j)/(2\beta)^k\), with \(\beta=\delta R/16\). The intermediate Jacobian in (9) costs less than two in the ensuing squared integrals.

The actual outer section at \(B_0+Z\) is compared with that at \(B_0\) by the [explicit vacuum derivative](su3-explicit-fast-vacuum-derivative.md). Its directional norm is at most \(96/r\). The cut inner root line has \(\||Z|\chi_2\|\le3\ell^{-1/2}\), so this contribution is at most
\[
288\delta^{-1/2}R^{-3/2}\|u\|.
\]
The line at \(B_0\) is the exact product just described. The two normalized cut profiles differ only where the complete fast radius exceeds \(1/2\); the Gaussian bound \(2^{24}e^{-\delta R/16}\) on this tail, and \(e^{-x}\le6x^{-3}\), put their difference below \(2^{50}\delta^{-4}R^{-3/2}\|u\|\). All profiles are retained in this estimate.

The actual physical transition acts by its coordinate pullback, \(\sqrt{\operatorname{Jac}\Phi}\), and the full SU(3) fermionic gauge action. The latter differs from the identity by at most \(28|\xi|\), since the unit color generator has the full-module norm bound 28. Apply the fundamental theorem of calculus along (9). Equations (6), (8), and (14)–(15) give the following deliberately rounded bounds:

\[
\begin{array}{c|c}
\text{term}&\text{bound on its extraction contribution}\\ \hline
\text{fast argument of the known kernel}
&2^{128}\delta^{-16}R^{-3/2}\|u\|\\
\text{slow argument of the known kernel}
&2^{141}\delta^{-18}R^{-3}\|u\|\\
\text{density and physical gauge action}
&2^{124}\delta^{-16}R^{-3}\|u\|\\
\text{argument of the unknown input}
&2^{124}\delta^{-16}\bigl(R^{-3/2}\|u\|+R^{-2}q_{H_3}[u]^{1/2}\bigr).
\end{array}
\tag{16}
\]

Here the last row uses (13). Its pre-transfer coefficient is the fast norm of \(128\delta^{-2}t^2\chi_t/R\), bounded with (14)–(15), and then a single first derivative of the actual input. In particular it does not require an oscillator moment of that input. The first two rows use the corresponding known-kernel derivatives in (14); the worst displayed products are \(128\cdot24\cdot8000\cdot2^{100}\) and \(128\cdot2^{112}(400+2^{18})\), which fit the stated powers. The density and gauge row follows from (6) and (11).

The sum of (16), the section variation and the profile tail is bounded by the right side of (2). This proves (2) on the smooth physical core. The physical form bound (13) and closure give the stated arbitrary-input domain version.

## Explicit commuting-base partition

The following is a newly specified auxiliary partition for numerical capture. It does not alter the analytic branch's fixed reference, penalty source or probe.

Let \(\lambda=(\lambda_1,\lambda_2,\lambda_3)\in(\mathbb R^9)^3\), \(\sum\lambda_i=0\), and \(\varrho^2=\sum|\lambda_i|^2\). Put

\[
z_p=|\lambda_i-\lambda_j|^2/\varrho^2,
\quad \sum_{p=12,13,23}z_p=3,
\quad a=\epsilon^2/8=2^{-27}.
\tag{17}
\]

Use the explicit quintic \(h(v)=6v^5-15v^4+10v^3\) on \([0,1]\), extended by zero and one, and set \(\theta(v)=h(v-1)\). Its first two derivative norms are at most 2 and 6. This \(C^2\cap W^{3,\infty}\) switch suffices for the charge and Hamiltonian cutoff products used here and their smooth-core approximation.

At most one \(z_p\) is below \(2a\): two such sides would force the third squared side below \(8a\), contradicting \(\sum z_p=3\). Therefore

\[
t=\prod_p\theta(z_p/a),\qquad
b_p=1-\theta(z_p/a),\qquad
\sum_pb_p=1-t,
\quad D^2=(1-t)^2+t^2\ge\tfrac12.
\tag{18}
\]

The four weights are \(\vartheta_p=b_p/D\) and \(\vartheta_0=t/D\). They satisfy \(\sum_{j=0}^3\vartheta_j^2=1\), are Weyl equivariant, and have only one active binary label. The binary support has \(|B_0|^2/r^2=z_p/(2-z_p)<\epsilon^2/4\). The regular support has every pair gap above \(\sqrt a\,\varrho=\epsilon\varrho/(2\sqrt2)\).

Here are the full derivative constants. On the flat centered eigenvalue space of dimension 18, a pair function has \(z=\langle\lambda,A\lambda\rangle/\varrho^2\), with \(A^2=2A\), \(\operatorname{rank}A=9\). On the unique transition \(a<z<2a\),

\[
|Dz|^2=4z(2-z)/\varrho^2\le16a/\varrho^2,
\quad \|D^2z\|_{\rm op}\le4/\varrho^2,
\quad \|D^2z\|_{\rm F}\le12/\varrho^2,
\quad \Delta z=36(1-z)/\varrho^2.
\tag{19}
\]

The Hessian eigenvalues are \((4-2z)/\varrho^2\) and \(-2z/\varrho^2\), each with multiplicity nine. The chain rule gives
\[
|Dt|\le8a^{-1/2}/\varrho,
\quad \|D^2t\|_{\rm F}\le120a^{-1}/\varrho^2,
\quad |\Delta t|\le168a^{-1}/\varrho^2.
\]
For \(p(t)=((1-t),t)/\sqrt{(1-t)^2+t^2}\), direct differentiation gives \(|p'|\le2\), \(|p''|\le4\). Thus the collective flat derivative constants are \(16a^{-1/2}\), \(496a^{-1}\), and \(592a^{-1}\).

On the actual regular commuting stratum the six orbit directions have the root metric weights \(d_p^2\). The weights are gauge invariant. Each unit root-orbit Hessian entry is \(\langle D\vartheta,D\log d_p\rangle\), with \(|D\log d_p|=\sqrt2/d_p\); mixed base/orbit entries vanish. Since \(d_p\ge\sqrt a\varrho\) on derivative support, this adds at most six entries of collective norm \(16\sqrt2/(a\varrho^2)\). Consequently

\[
\boxed{
\left(\sum_j|\nabla\vartheta_j|^2\right)^{1/2}
<2^{18}/\varrho,
\quad
\left(\sum_j\|\operatorname{Hess}\vartheta_j\|_{\rm F}^2\right)^{1/2}
<2^{36}/\varrho^2,
\quad
\left(\sum_j|\Delta\vartheta_j|^2\right)^{1/2}
<2^{37}/\varrho^2.
}
\tag{20}
\]

The weights are constant near a double collision, so their invariant extension across that stratum has no singular derivative there. Equation (20) concerns the commuting base and its intrinsic orbit metric. A global physical denominator bound additionally requires a valid normal-foot covering, addressed only as a remaining obligation below.

## Actual shared-cutoff source

On the fixed regular overlap let \(\pi_{\rm d}\) be the actual direct normal-foot map. Define the literal common physical multipliers

\[
\mu_j(X)=\vartheta_j(\pi_{\rm d}(X)).
\tag{21}
\]

They satisfy the squared partition identity on this common tube. In a nested chart their placement is the physical multiplier before extraction; it is not commuted through \(H_3\) or silently replaced by \(\vartheta_j(A)\).

The first jet of the actual base projection, in ambient physical covectors, has

\[
\|D\pi_{\rm d}-P_{\rm Cartan}\|
\le256\delta^{-2}s/r
\tag{22}
\]

in the common frame. One can obtain (22) directly from (5): its gauge derivative has norm at most \(8/(\delta^2r)\), and its Cartan contribution is \([d\xi,q]\), because \([d\xi,A']\) is off diagonal. The coordinate-to-physical metric factors are bounded by (12). This estimate is more than sufficient; no sharp quadratic-fast jet is needed.

For a general common base weight \(\vartheta\) with \(|D\vartheta|\le G_1/R\), \(\|D^2\vartheta\|\le G_2/R^2\), let \(c_s(D\vartheta)\) be the common free Cartan charge symbol. Equations (6), (22), and the physical Clifford contraction bound give, after extraction with either actual bra,

\[
\|L_j[S_o,\vartheta\circ\pi_{\rm d}]u
-c_s(D\vartheta(A))L_ju\|
\le2^{140}\delta^{-24}(G_1+G_2)R^{-5/2}\|u\|.
\tag{23}
\]

The leading pointwise error is bounded by \(512G_1\delta^{-2}s/R^2\). Evaluating the base covector at \(A'\), and transporting the physical Clifford frame, adds terms bounded by \(64(G_1+G_2)\delta^{-2}(s^2+s^3)/R^3\). Use (14)–(15) for their fast-bra norms. This proves (23) with no derivative of \(u\).

The physical placement of the undifferentiated weight also has an explicit error:

\[
\|L_j(\mu_j u)-\vartheta_j(A)L_ju\|
\le2^{140}\delta^{-24}G_1R^{-3}\|u\|.
\tag{24}
\]

For the nested row this follows from \(|A'-A|\) in (6) and its Gaussian third moment; for the direct row it is exactly zero. Equation (24) records the original order of the physical cut. It is a Hilbert estimate and is not assigned an unproved form-graph improvement.

Transport every active nested output to the common direct output, and put \(L_0=L_{\rm d}\). Define the actual shared-cutoff source sum by

\[
\mathcal N_Ru:=\sum_{j=0}^3\vartheta_j(A)L_j[S_o,\mu_j]u.
\tag{25}
\]

Its leading common symbol cancels before taking norms:

\[
\sum_j\vartheta_jc_s(D\vartheta_j)L_ju
=\sum_j\vartheta_jc_s(D\vartheta_j)(L_j-L_{\rm d})u,
\quad
\sum_j\vartheta_jD\vartheta_j=0.
\tag{26}
\]

Apply (2) to each active row and (23) to each symbol remainder. There are at most four labels. This gives the useful parameterized bound

\[
\|\mathcal N_Ru\|
\le2^{156}\delta^{-30}(1+G_1+G_2)
\left(R^{-5/2}\|u\|+R^{-3}q_{H_3}[u]^{1/2}\right).
\tag{27}
\]

Inserting \(G_1=2^{18}\), \(G_2=2^{36}\) from (20) proves (3). If an additional actual angular patch multiplier is present, its own first and second derivative constants must be inserted in (27); the four-label count does not count an unspecified frame cover.

## Degree-four current payment

The complete-product degree-four [dual estimate](degree-four-complete-product-dual-bound.md) has the numerical constant \(D=2\cdot10^9<2^{31}\). The actual charge source and its partner are kept together as \((2q\mathcal N_Ru,\mathcal N_Ru)\), as in the [physical radial source budget](physical-radial-cutoff-source-budget.md). On this annulus the common fine center radius is at most \(6R\). Thus (3) implies

\[
\|\langle a\rangle^2\mathcal N_Ru\|^2
\le\frac{2^{412}\delta^{-64}}{R}
\left(\|u\|^2+q_{H_3}[u]\right).
\tag{28}
\]

The coefficient uses \((6R)^4\), the squared sum in (3), and \(R\ge1\). Cauchy–Schwarz in the actual source pair, followed by Young's inequality, costs less than \(2^{68}(4M+1)/\nu\) times (28). This proves (4), uniformly in the bounded current parameter. It neither differentiates the charge source nor assigns an independent equation to a discarded fast complement.

For an actual eigenvector and any fully specified physical cutoff \(\beta\), the graph factor in (4) can be replaced by the exact localization expression

\[
\|\beta\psi\|^2+q_{H_3}[\beta\psi]
=(1+E)\|\beta\psi\|^2
+\tfrac12\||\nabla_X\beta|\psi\|^2.
\tag{29}
\]

Additional chart or angular factors remain inside this actual derivative. There is no assumed global normalization constant in (29).

## Numerical entrance and remaining scope

A separate elementary estimate shows how a numerical global entrance can begin. Put \(\kappa^2=\sum_{i<j}\|[X_i,X_j]_{\mathbb R}\|^2\) and \(\rho=|X|\). Choose a spatial component of norm at least \(\rho/3\), diagonalize it, and split at its larger adjacent eigenvalue gap. That gap is at least \(\rho/(2\sqrt6)\). The resulting scalar binary radius is at least \(\rho/4\), and pinching off the external block gives

\[
|Y|\le2\sqrt6\kappa/\rho,
\qquad
\rho^2=r^2+|B|^2+|Y|^2,
\qquad
\kappa_B\le\kappa+|Y|^2.
\tag{30}
\]

If \(|B|\le\epsilon r/2\), the broad binary slow point has the required margin. Otherwise, when \(|Y|\le\rho/2\), one has \(|B|\ge\epsilon\rho/3\). Diagonalize a child spatial component of norm at least \(|B|/3\). If \(\kappa\le\rho^2/24\), then \(\kappa_B\le2\kappa\), and the inner off-diagonal tuple has norm at most \(9\sqrt2\kappa/(\epsilon\rho)\). The total discarded tuple consequently obeys
\[
f\le14\kappa/(\epsilon\rho).
\]
When \(\kappa\le\epsilon^2\rho^2/(54\sqrt2)\), the retained diagonal tuple has minimum joint gap at least \(\epsilon\rho/\sqrt6\); its external gaps keep the isolated component's gap because child conjugation gives convex combinations of its two child eigenvalues. In particular,

\[
\boxed{
\kappa^2\le2^{-36}\rho^2,\quad \rho\ge8192
\quad\Longrightarrow\quad
\text{a binary or regular pinched slow point lies within }7/32.
}
\tag{31}
\]

For the alternative low-potential condition \(\kappa^2\le A\rho\), an onset \(\rho\ge\max\{1,2^{36}A,2^{21}A^{1/3}\}\) makes the discarded tuple smaller than \(1/4\) and satisfies the same algebraic conditions. These are numerical pinching statements. The choices of diagonalizing components are not a smooth partition, and their discarded coordinates have not yet been proved to lie in the globally selected intrinsic normal tubes. Thus (31) is not promoted to a global physical denominator bound.

The local comparison applies at any fixed \(\delta\) satisfying (1). For example \(\delta=2^{-54}\) is smaller than a padded fraction of the existing protected refinement ratio \(\eta=10^{-11}e^{-8}\), so it covers that very narrow overlap once its stated radius onset is imposed. The deliberately large constants remain explicit powers of two after this substitution.

Equations (2)–(4) close the numerical Hilbert extraction and shared-cutoff charge-current comparison on the valid original overlap. A complete numerical capture proof still needs the global normal-foot reach and smooth physical covering that turn (20), (31) into a physical denominator statement, all extra patch derivatives if such patches are used, and any separate full form-graph or projection-transition current required by the global assembly. No unrestricted \(L^2\) translation estimate, full fine-form mismatch, global capture radius or parent bound-state conclusion is asserted here.
