# Center Yukawa vertex

Status: an arbitrary-state center-vertex bound with an error linear in the number of relative centers, and an exact frozen-vacuum cancellation of the second-order center/internal bilinear. Neither result supplies a dynamical estimate of the full ordinary Gibbs center current.

The [entry](../ENTRY.md) was read in full. This calculation addresses the internal cubic term in [spectral center probe](spectral-center-probe.md#internal-cubic-obstruction), using the [Hamiltonian normalization](normalization.md#component-identity) and the separated-root oscillator convention in the previously referenced [cluster comparison](../../bfss-low-temperature-energy/work/cluster-trace-upper.md#cross-coordinate-yukawa-estimate). The old unit was accessed read-only. No forum or partner unit is used.

## Color decomposition

Fix an ordered block decomposition with ranks \(n_1,\ldots,n_K\), where \(\sum_p n_p=N\). Diagonalize the longitudinal matrix within each block and suppose every cross gap satisfies

\[
\delta_{uv}=\lambda_u-\lambda_v\ge r>0,
\qquad u\in p,\quad v\in q,\quad p<q.
\tag{1}
\]

The ordering convention can always be reversed without changing the estimates. Choose an orthonormal basis of the tracefree block-center space,

\[
H_\ell=\operatorname{diag}(h_{\ell1}I_{n_1},\ldots,h_{\ell K}I_{n_K}),
\quad
\sum_p n_ph_{\ell p}=0,
\quad
\sum_p n_ph_{\ell p}h_{\ell' p}=\delta_{\ell\ell'},
\quad \ell=1,\ldots,K-1.
\tag{2}
\]

Their completeness relation and a useful consequence are

\[
\sum_\ell h_{\ell p}h_{\ell q}
=\frac{\delta_{pq}}{n_p}-\frac1N,
\qquad
\sum_\ell(h_{\ell p}-h_{\ell q})^2
=\frac1{n_p}+\frac1{n_q}=:a_{pq}.
\tag{3}
\]

For a single normalized center \(H\), write \(d_{H,pq}=h_p-h_q\). Then

\[
\sum_{p<q}n_pn_qd_{H,pq}^2
=N\sum_p n_ph_p^2-\left(\sum_pn_ph_p\right)^2=N.
\tag{4}
\]

Let \(C_B=i[B,\cdot]\) act on the real off-block Hermitian color space. It is real skew-symmetric. On the rectangular \((p,q)\) sector, let \(J\) denote multiplication by \(i\), with a consistent orientation. Then

\[
C_H=d_{H,pq}J,
\qquad J^{\mathsf T}=-J,
\qquad J^2=-I,
\qquad [C_T,J]=0
\tag{5}
\]

for every block-diagonal Hermitian \(T\). Its exact restricted color norm is

\[
\|C_T\|_{\mathrm{HS,cross}}^2
=2\sum_{p<q}
\left[n_q\operatorname{Tr}T_p^2+n_p\operatorname{Tr}T_q^2
-2\operatorname{Tr}T_p\operatorname{Tr}T_q\right].
\tag{6}
\]

In particular, a normalized internal generator, with \(\operatorname{Tr}T_p=0\) in every block, has squared norm

\[
\|C_T\|_{\mathrm{HS,cross}}^2
=2\sum_p(N-n_p)\operatorname{Tr}T_p^2\le2N.
\tag{7}
\]

The center/internal color inner product vanishes separately on every complete rectangular sector:

\[
\operatorname{Tr}_{pq}(C_H^{\mathsf T}C_T)
=2d_{H,pq}\left[n_q\operatorname{Tr}T_p-n_p\operatorname{Tr}T_q\right]=0.
\tag{8}
\]

## Arbitrary-state bound

Let \(\xi_\ell^\alpha\) be the normalized center Majoranas and \(\eta_{x,uv}^\alpha,\eta_{y,uv}^\alpha\) the two real-root fast Majoranas, all with CAR \(\{\psi_a,\psi_b\}=\delta_{ab}\). The center part of the transverse off-block Yukawa term is

\[
V_{\rm cen}=\sum_j Z_jB_j^{\rm cen},
\tag{9}
\]

where \(j\) runs over eight transverse directions and two real color coordinates per complex cross root. For each cross root define

\[
\zeta_{uv}^\alpha
=\sum_\ell(h_{\ell p}-h_{\ell q})\xi_\ell^\alpha,
\qquad
\{\zeta_{uv}^\alpha,\zeta_{uv}^\beta\}
=a_{pq}\delta_{\alpha\beta}.
\tag{10}
\]

Up to an irrelevant sign, each of its two coefficients is

\[
B_{A,x}^{\rm cen}
=i\zeta_{uv}^{\alpha}\Gamma^A_{\alpha\beta}\eta_{y,uv}^\beta,
\qquad
B_{A,y}^{\rm cen}
=-i\zeta_{uv}^{\alpha}\Gamma^A_{\alpha\beta}\eta_{x,uv}^\beta.
\tag{11}
\]

The orthogonality of \(\Gamma^A\) makes each expression a sum of sixteen commuting Majorana bilinears with eigenvalues \(\pm\sqrt{a_{pq}}/2\). Hence

\[
\|B_j^{\rm cen}\|\le8\sqrt{a_{pq}},
\qquad
(B_j^{\rm cen})^2\le64a_{pq}I.
\]

Summing the two real colors and eight directions proves the rank estimate

\[
\boxed{
\sum_j(B_j^{\rm cen})^2
\le1024\sum_{p<q}n_pn_qa_{pq}I
=1024N(K-1)I.
}
\tag{12}
\]

Combining the center modes inside \(\zeta_{uv}\) before taking norms is essential. A Cauchy estimate over the center index would introduce an unnecessary second factor \(K-1\).

Let \(s=m^2\ge0\), \(\Omega_{uv}=\sqrt{\delta_{uv}^2+s}\), and let

\[
N_b=\sum_j\Omega_j a_j^\dagger a_j,
\qquad
Z_j=\frac{a_j+a_j^\dagger}{\sqrt{2N\Omega_j}}.
\]

The exact oscillator completion gives, for every \(\varepsilon>0\),

\[
\varepsilon\Omega_j a_j^\dagger a_j+Z_jB_j^{\rm cen}
\ge-\frac{(B_j^{\rm cen})^2}{2\varepsilon N\Omega_j^2}.
\]

Consequently,

\[
\boxed{
V_{\rm cen}\ge-\varepsilon N_b
-\frac{512(K-1)}{\varepsilon r^2}I.
}
\tag{13}
\]

The same bound holds with \(V_{\rm cen}\) replaced by \(-V_{\rm cen}\). It is an arbitrary-state quadratic-form comparison in the frozen longitudinal fiber and does not require a fast-vacuum projection or factorization of the fermionic state. The coefficients commute with the transverse oscillator variables, which is all that the completion needs. Applying (4) instead of (3) proves the corresponding \(512/(\varepsilon r^2)\) error for one normalized center mode.

The comparison concerns this Yukawa term only. It does not remove the dependence of the moving spectral decomposition from the kinetic energy, or estimate the center-current correlation in the full Gibbs density.

## Vacuum contraction

For this section only, let \(P\) project onto the bosonic oscillator vacuum and the filled negative-energy fast fermion band, with identity on the slow fermion space. Let \(K_{\rm fast}=N_b+F_{\rm exc}\) be the nonnegative excitation Hamiltonian with this vacuum at zero, excluding its scalar massive residual energy. Write \(Q=1-P\) and \(R=QK_{\rm fast}^{-1}Q\). A center Yukawa vertex produces exactly one transverse boson and one fast-fermion excitation; their total energy is \(\Omega_{uv}+\delta_{uv}\).

For one normalized slow color \(B\), use

\[
V_B=i\sum_{A,a,c}f_{aBc}Z_A^a
\xi_B^\alpha\Gamma^A_{\alpha\beta}\eta_c^\beta.
\tag{14}
\]

The factor \(i\), without \(1/2\), follows from adding the two slow/fast fermion assignments in \(F=(i/2)f_{abc}x^a\psi^b\Gamma\psi^c\). The fast equal-time covariance has the real-color form

\[
\langle\eta_c^\alpha\eta_{c'}^\beta\rangle_P
=\frac12\delta_{cc'}\delta_{\alpha\beta}
\mathbin{\pm}\frac i2J_{cc'}\Gamma^1_{\alpha\beta}.
\tag{15}
\]

The sign depends on root orientation and does not enter the conclusions. The bosonic covariance is \(1/(2N\Omega_{uv})\) on each normalized real coordinate. Set

\[
w_{uv}=\frac1{\Omega_{uv}(\Omega_{uv}+\delta_{uv})}.
\tag{16}
\]

Take \(H\) central and \(T\) internal, with \(\operatorname{Tr}(HT)=0\), and put

\[
d_{T,uv}=(T_p)_{uu}-(T_q)_{vv}.
\]

The center vertex fixes the real root of the intermediate boson and fermion, so off-diagonal matrix entries of \(T_p,T_q\) cannot survive this contraction. The \(\Gamma^1\) component of (15) vanishes in color space. Equivalently, for the real symmetric diagonal root-weight matrix \(W\),

\[
\operatorname{Tr}_{pq}(C_H^{\mathsf T}WC_TJ)
=d_{H,pq}\operatorname{Tr}_{pq}(WC_T)=0,
\tag{17}
\]

using \([W,J]=[C_T,J]=0\), skew-symmetry of \(C_T\), and symmetry of \(W\). The remaining spinor kernel is the identity because \(\sum_{A=2}^9\Gamma^A\Gamma^A=8I\). The exact ordered contraction is therefore

\[
\boxed{
PV_HRV_TP
=\frac4N\sum_{p<q}\sum_{u\in p,v\in q}
d_{H,pq}d_{T,uv}w_{uv}
\sum_{\alpha=1}^{16}\xi_H^\alpha\xi_T^\alpha P.
}
\tag{18}
\]

The coefficient comes from eight transverse directions, boson variance \(1/(2N\Omega)\), fermion covariance \(1/2\), the two real colors, and denominator \(1/(\Omega+\delta)\). Its sign is positive: the two factors of \(i\) are canceled by moving the first fast Majorana through the second slow Majorana.

When each gap is constant within a block pair, (8) makes (18) zero already. For unequal gaps its real weighted color coefficient need not vanish. Nevertheless \(\{\xi_H^\alpha,\xi_T^\beta\}=0\) makes the displayed slow bilinear anti-Hermitian. Thus

\[
PV_TRV_HP=(PV_HRV_TP)^*=-PV_HRV_TP,
\]

and the complete mixed second-order effective Hamiltonian term vanishes exactly:

\[
\boxed{
-P(V_HRV_T+V_TRV_H)P=0.
}
\tag{19}
\]

This holds for unequal positive longitudinal gaps and for positive scalar mass as well. The spinor projector identity alone is not a vanishing identity: \(\sum_{A=2}^9\Gamma^A\Pi_\pm\Gamma^A=8\Pi_\mp\). The cancellation uses the full real-color covariance and both vertex orderings.

## Self-contraction

Taking the same center source at both vertices and using \(\sum_\alpha(\xi_H^\alpha)^2=8I\) gives

\[
\boxed{
PV_HRV_HP
=\frac{32}{N}\sum_{p<q}n_pn_qd_{H,pq}^2\overline w_{pq}P
\le\frac{16}{r^2}P,
}
\tag{20}
\]

where \(\overline w_{pq}\) is the average of (16) on the \((p,q)\) rectangle. The inequality uses \(w_{uv}\le1/(2r^2)\) and (4). In particular,

\[
\|K_{\rm fast}^{-1/2}V_HP\|\le\frac4r.
\tag{21}
\]

For the complete center vertex, contractions between distinct orthonormal center generators also cancel after adding their reverse order. Summing (20) therefore yields

\[
\boxed{
PV_{\rm cen}RV_{\rm cen}P
\le\frac{16(K-1)}{r^2}P.
}
\tag{22}
\]

This is a projected excitation-strength bound. It is stronger in constant than the arbitrary-state completion (13), but its scope is narrower.

## Remaining dynamical step

Equations (18)–(22) are exact algebra for the specified frozen vacuum and its excitation resolvent. They do not replace the full resolvent by this one, prove that the actual ordinary Gibbs state lies mostly in \(P\), or eliminate higher-order insertions of the internal Hamiltonian and coordinate-dependent connections. An energy bound permits only an excitation probability estimate of the order \(N^2/r\) times an energy density; this need not be small in the prescribed rank-first limit. Moreover, vertices acting on already excited fast states include exchange channels with energy difference \(\Omega-\delta\), which can be arbitrarily small. Those channels are absent from the vacuum calculation and are not controlled by its denominator \(\Omega+\delta\).

The arbitrary-state result (13) remains available without these vacuum assumptions and has only \(O(K/r^2)\) additive cost. Turning it into a quantitative estimate of the center/internal ordinary thermal correlation in the spectral probe, while retaining the complete kinetic current and the prescribed limit order, is still unresolved.
