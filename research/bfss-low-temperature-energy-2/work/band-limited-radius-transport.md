# Band-limited radius transport

The exact radial Duhamel sum rule removes the rank and mean-energy factors from radius transport through the positive energy-band filter. For \(M=\sqrt W\), \(B=f_RU\), \(Z=\mathcal G_b(B)\), and \(\beta b\le1\),

\[
\boxed{
\|\mathcal G_b(MB)-MZ\|_\rho
+\|\mathcal G_b(MB)-ZM\|_\rho
\le\frac{C_g}{b\sqrt\beta}.}
\tag{1}
\]

Consequently \(\|[M,Z]\|_\rho^2\le C_g/(\beta b^2)\). After normalization by \(N\), both errors vanish when rank is taken first. The radius-weighted symmetrized source therefore differs from an exact-band source by a subplanar thermal norm. This strengthens the energy-based transport estimate in [global radial source transport](global-radial-source-transport.md).

The proof does not propagate the initial commutators \([M,\mathcal LB]\) or \([M,\mathcal L^2B]\). It splits the radius operator itself by energy difference, controls the high-frequency part by the positive radial sum rule, and uses exact bandwidth to justify thermal multiplication in the remaining terms.

The [entry](../ENTRY.md) was read in full. The Markdown style skill is applied. The new deductions have not undergone independent review. Existing derivation notes are not modified by this continuation.

## Thermal spectral convention

Fix \(N\ge2\), \(s,\beta>0\), and let \(H=H_s\) be the original physical Hamiltonian, with

\[
\rho=\frac{e^{-\beta H}}{\operatorname{Tr}_{\rm phys}e^{-\beta H}},
\qquad
\|X\|_\rho^2=\operatorname{Tr}(\rho X^\dagger X),
\qquad
\mathcal L=\operatorname{ad}_H.
\tag{2}
\]

The positive Duhamel squared norm is

\[
\|X\|_{\mathrm D,\beta}^2
=\int_0^1\operatorname{Tr}(\rho^{1-t}X^\dagger\rho^tX)\,dt.
\tag{3}
\]

In the physical energy basis, \(\mathcal L\) acts on matrix elements by multiplication by \(E_m-E_n\). It is self-adjoint on the thermal operator Hilbert space. Write

\[
M=\sqrt W=\frac r{2c},\qquad
c=(2N)^{-1/2},\qquad
P=i[H,M]=cp_r.
\tag{4}
\]

The exact scalar kinetic identity is

\[
[M,[H,M]]=\frac12,
\qquad
\boxed{\beta\|P\|_{\mathrm D,\beta}^2=\frac12.}
\tag{5}
\]

The existing positive-mass radius and radial kinetic estimates justify the thermal double-commutator identity. The scalar regulator and all multiplication potentials commute with \(M\), so none contributes to the contact in (5).

Let \(g\) and \(k\) be the fixed real even multiplier and positive Schwartz time kernel from the global radial note. Thus

\[
0\le g\le1,\qquad g(0)=1,\qquad
\operatorname{supp}g\subset[-1,1],\qquad
k\ge0,\qquad \int k=1,
\]

\[
\mathcal G_b(X)=g(\mathcal L/b)X
=\int_{\mathbb R}b k(bt)X(t)\,dt,
\qquad
X(t)=e^{itH}Xe^{-itH}.
\tag{6}
\]

For a Hermitian contraction \(B\), \(Z=\mathcal G_b(B)\) is a Hermitian contraction with exact energy bandwidth \(b\). For the BFSS application, \(B=f_RU_\alpha\), and \([M,B]=0\).

## Thermal multiplication with a banded operator

Right multiplication by an arbitrary contraction need not contract \(\|\cdot\|_\rho\). Exact energy bandwidth supplies a replacement.

Suppose \(T\) is bounded and \(T_{mn}=0\) whenever \(|E_m-E_n|>\Lambda\). Divide the nonnegative energy axis into half-open intervals of length \(\Lambda\), with spectral projections \(E_j\). Only the three block diagonals \(E_{j+k}TE_j\), \(k=-1,0,1\), can be nonzero. On each such diagonal,

\[
\left\|e^{\beta H/2}
\left(\sum_jE_{j+k}TE_j\right)e^{-\beta H/2}\right\|
\le e^{\beta\Lambda}\|T\|.
\]

The blocks on one diagonal have orthogonal input and output spaces. Summing the three diagonals proves

\[
\boxed{
\|\rho^{-1/2}T\rho^{1/2}\|
\le3e^{\beta\Lambda}\|T\|,
\qquad
\|XT\|_\rho
\le3e^{\beta\Lambda}\|T\|\,\|X\|_\rho.}
\tag{7}
\]

This proof also supplies the bounded extension of the modular conjugation initially defined on finite-energy vectors. Left multiplication retains the ordinary estimate \(\|TX\|_\rho\le\|T\|\|X\|_\rho\).

There is a second useful band estimate. If \(Y\) has energy bandwidth \(\Lambda\), then its matrix elements give directly

\[
\boxed{\|Y^\dagger\|_\rho
\le e^{\beta\Lambda/2}\|Y\|_\rho.}
\tag{8}
\]

This applies to thermal \(L^2\) operators, without assuming an operator-norm bound for \(Y\). In particular, for Hermitian \(X\) and bounded Hermitian \(B\),

\[
\|\mathcal G_b(XB)\|_\rho
\le e^{\beta b/2}\|\mathcal G_b(BX)\|_\rho
\le e^{\beta b/2}\|B\|\,\|X\|_\rho.
\tag{9}
\]

If \(XB\) has not yet been shown thermally square integrable, the filtered product in (9) is defined by the adjoint of \(\mathcal G_b(BX)\); (8) gives its finite thermal norm. The approximation argument below identifies this with the needed filtered product.

## Low and high radius frequency

Choose a fixed real even smooth function \(\chi\) with \(0\le\chi\le1\), \(\chi=1\) on \([-1,1]\), and support in \([-2,2]\). Split

\[
M_{\rm lo}=\chi(\mathcal L/b)M,
\qquad M_{\rm hi}=M-M_{\rm lo}.
\tag{10}
\]

Both are Hermitian thermal \(L^2\) operators. The low part has bandwidth \(2b\), and the high part has no matrix elements with \(|E_m-E_n|\le b\).

For a Hermitian observable, the ratio of paired Duhamel and equal-time weights at energy difference \(\omega\) is

\[
h_\beta(\omega)
=\frac{\tanh(\beta\omega/2)}{\beta\omega/2},
\qquad h_\beta(0)=1.
\tag{11}
\]

The function \(\omega^2h_\beta(\omega)\) increases with \(|\omega|\), while \(h_\beta\) decreases. Since \(P=i\mathcal LM\), the split (10) gives

\[
\boxed{
\begin{aligned}
\|M_{\rm hi}\|_\rho^2
&\le\frac{\|P\|_{\mathrm D,\beta}^2}
{b^2h_\beta(b)},\\
\|\mathcal LM_{\rm lo}\|_\rho^2
&\le\frac{\|P\|_{\mathrm D,\beta}^2}
{h_\beta(2b)}.
\end{aligned}}
\tag{12}
\]

For \(\beta b\le1\), the denominators involving \(h_\beta\) have a positive numerical lower bound. Thus (5) implies

\[
\boxed{
\|M_{\rm hi}\|_\rho\le\frac{C}{b\sqrt\beta},
\qquad
\|\mathcal LM_{\rm lo}\|_\rho\le\frac{C}{\sqrt\beta}.}
\tag{13}
\]

No equal-time bound on \(\langle P^2\rangle\) or on the total energy enters (12)–(13).

For comparison, the same sum rule gives a rank-independent thermal displacement estimate:

\[
\boxed{
\|M(t)-M\|_\rho^2
\le\frac{t^2}{2\beta}+\frac{|t|}{2}.}
\tag{14}
\]

To see this, use \(x\coth x\le1+|x|\) and
\(\sin^2y\le\min(y^2,|y|)\) in the spectral ratio
\(4\sin^2(\omega t/2)/(\omega^2h_\beta(\omega))\). It is at most \(t^2+\beta|t|\), which multiplies \(\|P\|_{\mathrm D,\beta}^2=1/(2\beta)\). The product proof below additionally handles the insertion that is not controlled by thermal displacement alone.

## Exact product transport

Choose another fixed real even smooth function \(\eta\), equal to one on \([-3,3]\) and supported in \([-4,4]\), and set

\[
B'=\eta(\mathcal L/b)B.
\tag{15}
\]

Its time kernel is Schwartz, so \(B'\) is a bounded Hermitian operator with

\[
\|B'\|\le\|\check\eta\|_{L^1}\|B\|,
\qquad \operatorname{band}(B')\le4b.
\tag{16}
\]

Exact spectral support gives both

\[
\mathcal G_b(B')=\mathcal G_b(B)=Z,
\qquad
\mathcal G_b(M_{\rm lo}B')=\mathcal G_b(M_{\rm lo}B).
\tag{17}
\]

For the second equality, an output energy difference at most \(b\), combined with an \(M_{\rm lo}\) transition at most \(2b\), only sees \(B\) transitions at most \(3b\). The analogous equality holds with the product reversed.

Consider first the left-ordered transport error

\[
\mathcal G_b(MB)-MZ.
\]

The high-frequency terms obey, by (7) and (9),

\[
\|\mathcal G_b(M_{\rm hi}B)-M_{\rm hi}Z\|_\rho
\le\left(e^{\beta b/2}+3e^{\beta b}\right)
\|B\|\,\|M_{\rm hi}\|_\rho.
\tag{18}
\]

For the low part, (17) supplies the exact identity

\[
\mathcal G_b(M_{\rm lo}B)-M_{\rm lo}Z
=\int k_b(t)
[M_{\rm lo}(t)-M_{\rm lo}]B'(t)\,dt.
\tag{19}
\]

Use the band multiplication estimate (7) for \(B'(t)\), followed by

\[
\|M_{\rm lo}(t)-M_{\rm lo}\|_\rho
\le |t|\,\|\mathcal LM_{\rm lo}\|_\rho.
\]

Writing \(\mu_1=\int|t|k(t)\,dt\), this gives

\[
\|\mathcal G_b(M_{\rm lo}B)-M_{\rm lo}Z\|_\rho
\le3e^{4\beta b}\|\check\eta\|_{L^1}
\frac{\mu_1}{b}\|B\|\,
\|\mathcal LM_{\rm lo}\|_\rho.
\tag{20}
\]

Equations (12), (18), and (20) prove the general bound

\[
\boxed{
\|\mathcal G_b(MB)-M\mathcal G_b(B)\|_\rho
\le\frac{C_g}{b}\|B\|\,
\|i[H,M]\|_{\mathrm D,\beta},
\qquad \beta b\le1.}
\tag{21}
\]

The constant includes the fixed auxiliary cutoffs \(\chi,\eta\).

For the right-ordered error, use the corresponding reversed-product identity. The high part has bound

\[
\|\mathcal G_b(BM_{\rm hi})-ZM_{\rm hi}\|_\rho
\le2\|B\|\,\|M_{\rm hi}\|_\rho,
\]

and the low part is exactly

\[
\int k_b(t)B'(t)
[M_{\rm lo}(t)-M_{\rm lo}]\,dt.
\tag{22}
\]

Only ordinary left multiplication is needed in (22). This proves

\[
\boxed{
\|\mathcal G_b(BM)-\mathcal G_b(B)M\|_\rho
\le\frac{C_g}{b}\|B\|\,
\|i[H,M]\|_{\mathrm D,\beta}.}
\tag{23}
\]

In particular, (23) is not inferred by taking the adjoint of (21) and identifying two Gibbs norms.

For the physical radial probe, \(MB=BM\), \(\|B\|\le1\), and (5) holds. Equations (21)–(23) prove (1), as well as

\[
\boxed{
\|[M,Z]\|_\rho^2\le\frac{C_g}{\beta b^2},
\qquad
\left\|\mathcal G_b(MB)-\frac12\{M,Z\}\right\|_\rho
\le\frac{C_g}{b\sqrt\beta}.}
\tag{24}
\]

The cutoff radius \(R\), the mass, the rank and the total Gibbs energy do not occur in these constants.

## Radius-weighted bandwidth and Ward consequence

Let

\[
Y=\mathcal G_b(C_B),\qquad
C_B=MB,\qquad
\widetilde C=\frac12\{M,Z\}.
\tag{25}
\]

The source \(Y\) itself has exact energy bandwidth \(b\), despite being unbounded. Its thermal norm is finite because \(C_B\) has finite thermal norm and the filter contracts that norm. Equation (24) shows

\[
\boxed{
\frac1{N^2}\|Y-\widetilde C\|_\rho^2
\le\frac{C_g}{\beta N^2b^2},
\qquad
\frac1{N^2}\|
\mathbf1_{\{|\mathcal L|>b\}}\widetilde C
\|_\rho^2
\le\frac{C_g}{\beta N^2b^2}.}
\tag{26}
\]

Thus the complete radius-weighted source has a subplanar high-energy-difference tail. This statement is stronger than exact bandwidth of its bounded fermion factor alone.

The actual weak Ward functional for physical source families is

\[
\mathcal K(O)
=\frac{\beta s}{16N^2}\sum_\alpha
\mathscr D_\beta(C_{X,\alpha},O_\alpha).
\]

Duhamel Cauchy–Schwarz and \(C_{X,\alpha}^2=W\) now give

\[
\boxed{
\frac{|\mathcal K(Y)-\mathcal K(\widetilde C)|}{s}
\le\frac{C_g\sqrt\beta}{Nb}\sqrt{\langle w\rangle}.}
\tag{27}
\]

The same estimate compares \(MZ\), \(ZM\), and their Hermitian average. The source family is independent of \(\beta\), so (27) applies to a signed two-temperature difference with the sum of the two bounds.

On a compact positive inverse-temperature interval, the known estimate \(\langle w\rangle\le C_I\ell(s)/s\), \(\ell(s)=\log(e/s)\), gives for \(b^2=s^\kappa\)

\[
\frac{|\mathcal K(Y)-\mathcal K(\widetilde C)|}{s}
\le\frac{C_{I,g}}N
s^{-(1+\kappa)/2}\ell(s)^{1/2}.
\tag{28}
\]

For \(\kappa<1\) this has an integrable mass envelope and its integral tends to zero as rank tends to infinity. It is therefore a rank-first vanishing transport error, rather than merely a uniform integrable error. The simultaneous exterior-Clifford window \(0<\kappa<\delta/2\), \(R^2=s^{-\delta}\), \(0<\delta<1\), remains available.

The improvement also removes the radius-commutator terms in a reflected-current calculation at fixed mass after rank is taken first. For example,

\[
\frac1{N^2}|\langle\{Q,[M,Z]\}\rangle|
\le\frac{C_g\sqrt u}{Nb\sqrt\beta}.
\tag{29}
\]

Terms with \(Z\) on both sides satisfy the same scaling, using (7) and the positive energy insertion
\(\langle ZHZ\rangle\le\langle H\rangle+\beta\|[H,Z]\|_\rho^2/2\).
The contraction-defect and signed energy-covariance terms in the full reflected current are not evaluated by this argument.

## Domain and limiting argument

At each fixed positive mass, \(M\) has finite thermal squared norm. The contact (5) and the spectral bounds (12) also give all low-frequency derivative norms used above. To prove the product identities without assuming unbounded right multiplication is continuous, first replace \(M\) by its finite-energy compression \(E_{\le L}ME_{\le L}\). Every matrix product and spectral-support statement is then elementary.

The compressed low and high parts converge in the thermal norms in (12). Right multiplication by \(Z\) and by \(B'\) is continuous by (7). The filtered product with high radius on the left converges by (9), because its adjoint has the bounded factor \(B\) on the left. The reversed-product identities use ordinary left multiplication throughout. This proves convergence of (18)–(23) and identifies the products with the existing physical thermal products. The equality \(MB=BM\) is used only after the two ordered transport bounds have been established; it need not be imposed on the finite-energy compressions.

The finite-energy sums also prove (5) with coordinate cutoffs removed using the established radius and radial kinetic domains. No self-adjoint half-line momentum is required. The result neither assumes that an initial double commutator stays small under time evolution nor introduces a norm bound on the unfiltered inserted radial velocity.
