# Potential-weighted Yukawa transfer

The slow-leg contribution to the transverse Yukawa commutator admits a global commutator-potential bound. The same bound controls the entire transverse piece connecting sufficiently separated \(X_1\) spectral values. Both gain a second inverse power of the filter scale. After the Gaussian smoothing used for the actual kinetic estimate, the slow leg has an additional explicitly controlled radius term with a smaller coefficient.

These estimates leave one low-frequency cubic-leg current. They give an actual-Gibbs estimate with compatible mass exponents below \(1/2\) for every other term. An exact modified source absorbs the entire low-frequency Yukawa commutator and has a potential-only envelope, but identifying that modified source in a reconstruction of the original current remains a separate task.

A second positive result is that the full band-diagonal transverse Yukawa matrix cannot close the one-particle fast gap on an ordered spectral rectangle, regardless of its amplitude. This supports an exact inverse for a source projected to three full fast creators. It does not give a gap for all cubic Liouvillian channels or identify that projected source with the original \(\Gamma^1\)-polarized channel.

The [entry](../ENTRY.md) was reread in full. The primitive \(D_R\), source \(\mathcal A_R=[F_1,D_R]\), probe \(v\), and Gaussian smoothing are those of [soft spectral coherent current](soft-spectral-coherent-current.md). The full transverse color contraction is proved in [soft current Yukawa transfer](soft-current-yukawa-transfer.md). All norms below are operator norms on the original fermion module unless a matrix Hilbert–Schmidt norm is indicated.

## Spectral frequency split

Write \(x=X_1\), \(Y_i=X_i\) for \(i=2,\ldots,9\). Choose a fixed even real smooth function \(\ell\) with

\[
0\le\ell\le1,\qquad
\ell(u)=1\quad(|u|\le1/2),\qquad
\ell(u)=0\quad(|u|\ge1),
\]

and put \(h=1-\ell\). At each actual \(x\), define

\[
Y_{i,<}=\ell(\operatorname{ad}_x/R)Y_i,\qquad
Y_{i,>}=h(\operatorname{ad}_x/R)Y_i.
\tag{1}
\]

In an eigenframe this multiplies the matrix entry \(Y_{i,ab}\) by \(\ell((\lambda_a-\lambda_b)/R)\) or \(h((\lambda_a-\lambda_b)/R)\). Evenness preserves Hermiticity. Both maps contract the matrix Hilbert–Schmidt norm, and \(|h(u)|\le2|u|\). Hence

\[
\boxed{
\|Y_>\|_{{\rm HS},8}
\le\frac2R\|[x,Y]\|_{{\rm HS},8},
\qquad
\|[x,Y_<]\|_{{\rm HS},8}\le\|[x,Y]\|_{{\rm HS},8}.
}
\tag{2}
\]

Here \(\|[x,Y]\|_{{\rm HS},8}^2=\sum_{i=2}^9\|[x,Y_i]\|_{\rm HS}^2\). The low-frequency part has no matrix entries between different selected filter bands, whose mutual separations exceed \(R\). It may connect a selected band to nearby spectral values outside the filters. Thus it is a precise spectral-frequency split, not a claim that every low-frequency matrix commutes with \(x\).

Only the multiplication interaction is split. No spectral-frequency factor is appended to the primitive, so no derivative of (1) enters its kinetic commutator.

Define the positive partial quartic potential and its actual normalized Gibbs moment by

\[
V_{1\perp}(X)=\frac N2\sum_{i=2}^9\|[X_1,X_i]\|_{\rm HS}^2
\le V(X),\qquad
\mathfrak v_{1\perp,N}=\frac{\langle V_{1\perp}\rangle}{N^2}.
\tag{3}
\]

This normalization agrees with \(V=(N/4)\sum_{i,j}\|[X_i,X_j]\|_{\rm HS}^2\).

## High-frequency interaction

The full weighted cubic contraction gives, uniformly in the primitive argument \(y\),

\[
\|[F_\perp(Y),D_R(y)]\|
\le C\frac{N^{3/2}}R\|Y\|_{{\rm HS},8}.
\tag{4}
\]

Combining (2) and (4) proves

\[
\boxed{
\|[F_\perp(Y_>(x)),D_R(y)]\|
\le C\frac{N^{3/2}}{R^2}
\|[x,Y]\|_{{\rm HS},8}.
}
\tag{5}
\]

The two arguments \(x,y\) need not coincide. In particular, with

\[
D_{R,\sigma}(x)=\int D_R(x-Z)\,d\gamma_\sigma(Z),
\qquad \sigma^2=\frac aN,
\tag{6}
\]

the matrices \(Y_>(x)\) are held fixed during convolution. Integrating (5) gives the same estimate for \(D_{R,\sigma}(x)\). Thermal Cauchy–Schwarz and (3) yield the positive actual-state bound

\[
\boxed{
\frac{|\langle[F_\perp(Y_>),D_{R,\sigma}]\rangle|}{N^2}
\le C\frac{\sqrt{\mathfrak v_{1\perp,N}}}{R^2}.
}
\tag{7}
\]

There is no Gaussian displacement error in (7). Its potential is evaluated at the actual \(X_1\), because the split (1) was made there and (4) is uniform in \(y\).

## Slow leg

For the probe

\[
v(y)=\left[Rf((y-\theta I)/R)\right]_0,
\]

the matrix divided-difference identity gives, for every Hermitian \(Y_i\),

\[
\boxed{
\|[Y_i,v(y)]\|_{\rm HS}
\le\|f'\|_\infty\|[Y_i,y]\|_{\rm HS}.
}
\tag{8}
\]

Indeed, in an eigenframe the ratio of the two commutator coefficients is the divided difference of \(u\mapsto Rf((u-\theta)/R)\), whose absolute value is at most \(\|f'\|_\infty\). Trace subtraction does not affect the commutator.

Write each term of \(D_R(y)\) in its established form as a constant multiple of

\[
\int_0^\infty t\,Q_t(y)\zeta_\beta(y)\,dt,
\qquad \zeta_\beta=v\cdot\psi_\beta,
\]

with the original fixed spin sum and anti-Hermitian adjoint prescription. Split its commutator with \(F_\perp(Y)\) by the ordinary derivation rule:

\[
[F_\perp,Q_t\zeta_\beta]
=[F_\perp,Q_t]\zeta_\beta
+Q_t[F_\perp,\zeta_\beta].
\]

Let \(\mathcal C_y(Y)\) denote the complete cubic-leg contribution and \(\mathcal S_y(Y)\) the complete slow-leg contribution, including that spin sum and adjoint prescription. Thus

\[
[F_\perp(Y),D_R(y)]
=\mathcal C_y(Y)+\mathcal S_y(Y).
\tag{9}
\]

The undifferentiated cubic bound is \(\|Q_t(y)\|\le C N^{3/2}e^{-4Rt}\). The one-particle Yukawa action on the slow leg has color coefficient \([Y_i,v(y)]\). Equation (8), followed by the integral \(\int_0^\infty t e^{-4Rt}\,dt=(16R^2)^{-1}\), proves

\[
\boxed{
\|\mathcal S_y(Y)\|
\le C\frac{N^{3/2}}{R^2}
\|[y,Y]\|_{{\rm HS},8}.
}
\tag{10}
\]

This is a global estimate for arbitrary noncommuting transverse matrices, not only for the high-frequency piece.

For the actual low-frequency remainder after smoothing, set

\[
\mathcal S_{<,\sigma}(x,Y)
=\int\mathcal S_{x-Z}(Y_<(x))\,d\gamma_\sigma(Z),
\]

and define \(\mathcal C_{<,\sigma}\) similarly. The Gaussian in (6) has independent real color coordinates of variance \(a/(2N)\). The adjoint Casimir identity in trace normalization gives, for every fixed traceless Hermitian matrix \(A\),

\[
\boxed{
\mathbb E_Z\|[Z,A]\|_{\rm HS}^2
=\frac a{2N}\sum_b\|[t_b,A]\|_{\rm HS}^2
=a\|A\|_{\rm HS}^2.
}
\tag{11}
\]

The same formula holds after summing the eight transverse matrices. Equations (2), (10), and (11) therefore give the pointwise estimate

\[
\|\mathcal S_{<,\sigma}\|
\le C\frac{N^{3/2}}{R^2}
\left(\|[x,Y]\|_{{\rm HS},8}
+\sqrt a\,\|Y\|_{{\rm HS},8}\right).
\tag{12}
\]

Let \(w_{\perp,N}=\langle(N/2)\sum_{i=2}^9\operatorname{Tr}X_i^2\rangle/N^2\). Its actual Gibbs consequence is

\[
\boxed{
\frac{|\langle\mathcal S_{<,\sigma}\rangle|}{N^2}
\le\frac C{R^2}
\left(\sqrt{\mathfrak v_{1\perp,N}}
+\sqrt a\,\sqrt{w_{\perp,N}}\right).
}
\tag{13}
\]

The second term in (13) is retained. Replacing \(v(x-Z)\) by \(v(x)\) inside the commutator would incorrectly omit it.

## Actual source estimate

The interaction split and the derivation split are exact:

\[
[F_\perp(Y),D_{R,\sigma}]
=[F_\perp(Y_>),D_{R,\sigma}]
+\mathcal C_{<,\sigma}+\mathcal S_{<,\sigma}.
\tag{14}
\]

Combining the coherent-state kinetic and source-smoothing bounds with (7) and (13) gives

\[
\boxed{
\begin{aligned}
\frac{|\langle\mathcal A_R\rangle|}{N^2}
\le{}&
\frac{|\langle\mathcal C_{<,\sigma}\rangle|}{N^2}\\
&+C\left[
\frac{\sqrt{t_N}+\sqrt{\mathfrak v_{1\perp,N}}}{R^2}
+\frac1{R^2\sqrt a}
+\frac{\sqrt a}{R}
+\frac{\sqrt a\,\sqrt{w_{\perp,N}}}{R^2}
\right].
\end{aligned}
}
\tag{15}
\]

Here \(t_N=\langle T\rangle/N^2\), and every expectation is in the original singlet Gibbs density. The complete kinetic term, including the mixed orbit charge and moving frame, is covered by the coherent-state theorem. No frozen-state or fast-occupation assumption enters (15).

For \(a=R^{-1}\), (15) becomes

\[
\frac{|\langle\mathcal A_R\rangle|}{N^2}
\le\frac{|\langle\mathcal C_{<,\sigma}\rangle|}{N^2}
+C\left[
\frac{\sqrt{t_N}+\sqrt{\mathfrak v_{1\perp,N}}}{R^2}
+R^{-3/2}
+\frac{\sqrt{w_{\perp,N}}}{R^{5/2}}
\right].
\tag{16}
\]

Using the established [component-energy bounds](soft-inertia-supercharge-probe.md) and [radius bound](soft-current-yukawa-transfer.md),

\[
t_N,\ \mathfrak v_{1\perp,N}
\le C s^{-1/2}L(s)^{1/2},
\qquad
w_{\perp,N}\le C\frac{L(s)}s,
\qquad L(s)=1+\log(1/s),
\]

and \(R=s^{-\alpha}\), all displayed remainders in (16), divided by \(s\), are integrable for \(\alpha>1/5\). This interval overlaps \(\alpha<1/2\). The statement does not include the retained \(\mathcal C_{<,\sigma}\) term.

More generally choose \(a=R^{-p}\), \(0<p<4\). The two pure smoothing terms become \(R^{-2+p/2}\) and \(R^{-1-p/2}\), while the radius term is \(\sqrt{w_{\perp,N}}/R^{2+p/2}\). The displayed remainder in (15) is then integrable whenever

\[
\boxed{\alpha>\max\left\{\frac18,\frac1{4+p}\right\}.}
\tag{17}
\]

For every fixed \(\alpha>1/8\), a choice \(p<4\) sufficiently close to four satisfies (17). This optimization concerns only the already controlled terms.

## Exact modified source

There is also an exact formulation that incorporates the low-frequency interaction into the source. Define

\[
\mathcal A_{{\rm comp},R,\sigma}
=\mathcal A_R+[F_\perp(Y_<),D_{R,\sigma}].
\tag{18}
\]

This is a specified Hermitian multiplication observable on the original Hilbert space. Actual Gibbs stationarity and the longitudinal source-smoothing identity give

\[
\langle\mathcal A_{{\rm comp},R,\sigma}\rangle
=-\langle[T,D_{R,\sigma}]\rangle
-\langle[F_\perp(Y_>),D_{R,\sigma}]\rangle
-\langle\mathcal R_\sigma\rangle,
\tag{19}
\]

where \(\mathcal R_\sigma=[F_1,D_{R,\sigma}]-\mathcal A_R\) is the already controlled source-smoothing error. Therefore

\[
\boxed{
\frac{|\langle\mathcal A_{{\rm comp},R,\sigma}\rangle|}{N^2}
\le C\left[
\frac{\sqrt{t_N}+\sqrt{\mathfrak v_{1\perp,N}}}{R^2}
+\frac1{R^2\sqrt a}+\frac{\sqrt a}{R}
\right].
}
\tag{20}
\]

With \(a=R^{-1}\), (20) has a mass-integrable envelope for every \(\alpha>1/8\). This proves a positive actual-state estimate for the modified source. It does not prove that the added term in (18) is supplied, with the required coefficients, by a reconstruction of the original current. In particular, (20) cannot be substituted for (15) without addressing that reconstruction.

## Full band-diagonal fast gap

Fix a spectral decomposition into color bands, and let

\[
Y_{i,{\rm bd}}=\sum_pP_pY_iP_p
\]

be strictly band diagonal. Consider an ordered rectangle \(\mathcal M_{pq}\) whose Sylvester operator obeys

\[
\mathcal R_{pq}Z=X_pZ-ZX_q,\qquad
\mathcal R_{pq}\ge g_{pq}I,\qquad g_{pq}>0.
\]

The inequality is for the Hermitian Sylvester operator on the rectangle. The full one-particle Yukawa matrix on this rectangle is

\[
\mathsf K_{pq}
=\Gamma^1\otimes\mathcal R_{pq}
+\sum_{i=2}^9\Gamma^i\otimes
\left(Y_{i,p}\,\cdot-\cdot\,Y_{i,q}\right).
\tag{21}
\]

In the \(\Gamma^1\) eigenspace decomposition, every transverse gamma matrix is off diagonal. Thus

\[
\mathsf K_{pq}
=
\begin{pmatrix}
\mathcal R_{pq}\otimes I_8&B\\
B^\dagger&-\mathcal R_{pq}\otimes I_8
\end{pmatrix},
\tag{22}
\]

with arbitrary \(B\). No commutation between \(B\) and \(\mathcal R_{pq}\) is needed.

For \(-g_{pq}<\lambda<g_{pq}\), the upper block \(\mathcal R_{pq}-\lambda\) is positive and invertible. Its Schur complement in \(\mathsf K_{pq}-\lambda\) is

\[
-(\mathcal R_{pq}+\lambda)
-B^\dagger(\mathcal R_{pq}-\lambda)^{-1}B,
\]

which is strictly negative. Hence

\[
\boxed{
\operatorname{spec}\mathsf K_{pq}
\cap(-g_{pq},g_{pq})=\varnothing.
}
\tag{23}
\]

The positive and negative spectral subspaces have equal dimension, as follows by continuously turning off \(B\) without closing the gap. Equation (23) holds for arbitrarily large, internally noncommuting band-diagonal transverse matrices. It avoids a small-amplitude hypothesis on that interaction.

For three ordered bands, polarize each edge using the positive and negative spectral subspaces of its full matrix (21). A product of three fast creators then has frequency at least

\[
g_{12}+g_{23}+g_{13}.
\tag{24}
\]

If its slow multiplier commutes with the full band-diagonal Yukawa Hamiltonian, as a block-central slow Majorana does, that frequency bound is unchanged. For a pure-creation source \(Z_{+++}\), set

\[
W_{+++}
=\int_0^\infty e^{-t\,\operatorname{ad}_{F_{\rm bd}}}
Z_{+++}\,dt,\qquad
D_{+++}=W_{+++}-W_{+++}^\dagger.
\]

Independent CAR attenuation on the three fast edges bounds the integrand by \(e^{-t(g_{12}+g_{23}+g_{13})}\|Z_{+++}\|\). Consequently

\[
\boxed{
[F_{\rm bd},D_{+++}]=Z_{+++}+Z_{+++}^\dagger,
\qquad
\|D_{+++}\|
\le\frac{2\|Z_{+++}\|}{g_{12}+g_{23}+g_{13}}.
}
\tag{25}
\]

The full pure-creation component of a fixed cubic source can be extracted by the three edge number-rotation Fourier projections, each of norm at most one. Thus this projection does not increase its operator norm. Formula (25) is a positive route to including the complete band-diagonal Yukawa term in a physical fast inverse.

Its scope is narrower than a full Liouvillian gap. Already for commuting rank-one color centers with relative vectors \(a,b,a+b\), the cubic frequencies include

\[
\pm|a|\pm|b|\pm|a+b|,
\]

which can vanish. The original \(\Gamma^1\)-polarized triangle generally has components in those mixed-sign sectors after the full polarization is introduced. They remain part of the source reconstruction; neither (23) nor (25) removes them. A noncentral slow multiplier can introduce additional slow frequencies and must also be retained or controlled.

The spectral gap in (23) is a pointwise statement on a fixed band decomposition. This note does not assert the global directional derivative bounds needed to apply the coherent-state transfer theorem to the new fully polarized primitive. Those bounds, together with source reconstruction or a positive estimate of the remaining mixed-sign channels, are the next requirements.
