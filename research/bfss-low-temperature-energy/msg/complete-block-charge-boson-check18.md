# Axial boson vacuum and residual charge

## Checked conclusion

The actual anisotropic axial boson vacuum can carry nontrivial slow charge through its dependence on the slow background. In an explicit `2+1` block example, the projected fast-vacuum partial trace has an adjoint slow component bounded below independently of the axial gap. Thus the actual frequency-dependent occupation operator cannot directly replace the group-invariant reference occupation used in the previous charge theorem.

The obstruction holds for the unrestricted oscillator fiber. It also holds for the actual fixed Gram Dirichlet cap as the gap grows: the capped heat operator converges to the covariant Gaussian vacuum in the precise sense proved below. This capped statement remains valid for `tau=r^(-a)` with `0<a<1/2`. It does **not** assert nondecay for the distinct scaling `tau=ell/sqrt(r)` with fixed `ell`; that case has a positive Dirichlet ground shift proportional to `r`.

The [entry](../ENTRY.md), [problem](../input/problem.md), and [charge task](complete-block-charge-task18.md) were read, together with [cluster charge control](../work/cluster-charge-control.md), [charge-amplitude control](../work/charge-amplitude-control.md), and [bounded charge-to-singlet comparison](../work/bounded-charge-singlet.md). The conclusion is an obstruction to a proposed projected-operator charge estimate. It is not a counterexample to the physical thermal claim or to a Gibbs-weighted charge estimate.

An independent checker read all 24 numbered displays and the complete supporting prose. The Gaussian normalization, spherical coefficient, actual positive-volume base localization, Dirichlet ground estimate, excited heat tail, fermion trace factor, projected operator convergence, and fixed-width-cap qualification all pass without mathematical correction. No old file is changed.

## Projected operator

Let the slow base be invariant under the actual residual group `H`, and let its slow coefficient space include the complete slow fermion module. Write the separate group actions as `U_s(h)` and `U_f(h)`, and define the total invariant projection

\[
P_H=\int_H U_s(h)\otimes U_f(h)\,dh.
\tag{1}
\]

Haar measure is normalized to one. Let `N_b(B)=H_b(B)-E_0(B)` be the actual axial oscillator excitation energy, with its frequency-dependent ground energy subtracted. Let `N_F^0` be the fixed balanced axial fermion excitation number. Its vacuum is an `H`-invariant line. For `theta>0`, put

\[
T_{\beta,B}
=\exp[-\beta(N_b(B)+\theta rN_F^0)],
\qquad
Q_{\beta,r}
=\operatorname{Tr}_{\rm f}\!\left(P_H M_{T_{\beta,B}}\right).
\tag{2}
\]

The same notation will be used with the actual Dirichlet axial oscillator in place of `H_b`; its ground subtraction remains the unrestricted `E_0(B)`. Covariance gives `T_(hB)=U_f(h)T_B U_f(h)^*`, so the decomposable operator in (2) commutes with `P_H`. Thus its product with `P_H` is positive. The fast partial trace is defined weakly by increasing finite fast projections. If the fiber heat traces are uniformly bounded, it is a bounded positive slow operator and

\[
0\le Q_{\beta,r}\le
\left(\operatorname*{ess\,sup}_B\operatorname{Tr}_{\rm f}T_{\beta,B}\right)I_s.
\tag{3}
\]

It commutes with the slow `H` action. On scalar slow coefficients, or on a fixed invariant slow Fock vector, its weak kernel formula is

\[
(Q_{\beta,r}f)(B)
=\int_H \operatorname{Tr}_{\rm f}
\bigl(T_{\beta,B}U_f(h)\bigr)f(h^{-1}\!\cdot B)\,dh.
\tag{4}
\]

This is a projected partial trace; it is not the ordinary scalar fiber trace. The latter does not determine the charged blocks of (4).

## Explicit physical block family

Take `N=3`, with block ranks `2+1` and `H=S(U(2) times U(1))`. For a unit vector `n` on the two-sphere, let

\[
B_1(\mu,t,n)
=\operatorname{diag}\!\left(-\frac\mu3 I_2+t\,n\cdot\sigma,\frac{2\mu}3\right),
\qquad
E_n=\mu I_2-t\,n\cdot\sigma,
\qquad \mu>t>0.
\tag{5}
\]

The full matrix is traceless. The two positive cross frequencies are `mu-t` and `mu+t`. Choose

\[
\mu=ar,\qquad t=br,\qquad a>b>0,\qquad a-b>1,
\qquad \eta=\frac ba\in(0,1).
\tag{6}
\]

For example, `a=2`, `b=1/2` gives minimum gap `3r/2` and `eta=1/4`. The transverse slow matrices may lie in any small invariant open subset of their prescribed Gram cap; they do not enter `N_b(B)`.

In each of the eight transverse directions, identify the physical real cross-coordinate space isometrically with `C^2`. If `z` denotes this complex coordinate, the physical off-block entry is `z/sqrt(2)`, so `|Y|_HS^2=|z|^2`. The normalized one-species oscillator vacuum is

\[
\phi_{E}(z)
=\left(\frac{N^2\det_{\mathbb C}E}{\pi^2}\right)^{1/2}
\exp\!\left[-\frac N2z^*Ez\right].
\tag{7}
\]

The complete bosonic vacuum `Phi_n` is the product of eight copies of (7), hence has 32 real coordinates. The positive, normalized choice satisfies exact covariance `Phi_(hn)=U_b(h)Phi_n`.

The fixed fermion vacuum is invariant under the full `H`. Indeed the ordered axial sign is constant on the two oriented cross spaces. The eight positive and eight negative spin chiralities carry opposite orientation determinant characters, which cancel. Equivalently, the balanced vacuum has zero infinitesimal `H` character and `H` is connected. There are 32 complex fast fermion excitation modes. All slow fermions, including the relative-center fermions, remain in the slow factor; one may choose its invariant exterior-algebra vacuum when testing (4).

## Gaussian overlap and adjoint coefficient

For two orientations `n,n'`, with `s=n dot n'`, the Gaussian integral gives

\[
\begin{aligned}
\langle\Phi_n,\Phi_{n'}\rangle
&=\left[
\frac{\det E_n^{1/2}\det E_{n'}^{1/2}}
{\det((E_n+E_{n'})/2)}
\right]^8\\
&=w_\eta(s)
:=\left[
\frac{1-\eta^2}
{1-\eta^2(1+s)/2}
\right]^8.
\end{aligned}
\tag{8}
\]

The determinants in the numerator mean the positive square roots of the two determinants. All factors of `N`, `r`, and the coordinate dilation cancel. The stabilizer of `n` acts trivially on `Phi_n`, so normalized full `H` Haar averaging descends to normalized sphere measure `d sigma`. Let `Q_vac` be (2) with `T_B` replaced by the product of its boson and fermion vacuum projections. On the slow orientation orbit,

\[
(Q_{\rm vac}f)(n)
=\int_{S^2}w_\eta(n\cdot n')f(n')\,d\sigma(n').
\tag{9}
\]

No orbit-volume factor occurs. This positive operator has spherical-harmonic eigenvalues

\[
\lambda_l(\eta)
=\frac12\int_{-1}^1w_\eta(s)P_l(s)\,ds.
\tag{10}
\]

In particular the adjoint, or spin-one, sector has the strictly positive eigenvalue

\[
\begin{aligned}
\lambda_1(\eta)
&=\frac14\int_{-1}^1(1-s^2)w_\eta'(s)\,ds\\
&\ge\frac43\eta^2(1-\eta^2)^8>0.
\end{aligned}
\tag{11}
\]

Here `w_eta'(s)=4 eta^2(1-eta^2)^8/[1-eta^2(1+s)/2]^9`, whose denominator is at most one. For `eta=1/4`, the lower bound is `(15/16)^8/12`. It is independent of `r`.

One can also read (9) as the slow reduced density of the normalized total-invariant vacuum section `n maps to Phi_n`. Its trace is one, and its adjoint probability is `3 lambda_1`. Thus the presence of slow charge does not mean that a separate scalar vacuum amplitude is noninvariant: the invariant section itself entangles the slow orientation with the fast Gaussian shape.

On the unrestricted fast fiber, `T_(beta,B)>=Pi_vac(B)` for every positive `beta,r,theta`. This comparison commutes with the total invariant projection, and fast partial trace preserves it. Therefore

\[
Q_{\beta,r}\ge Q_{\rm vac}.
\tag{12}
\]

The unrestricted projected adjoint component consequently never has an exponential gap suppression merely from the actual excitation energy.

## Positive-volume slow test

The example is not confined to a measure-zero orbit. In the block-diagonal first-matrix space, physical Lebesgue measure has the form

\[
dB_1=c\,t^2\,d\mu\,dt\,d\sigma(n),\qquad c>0.
\tag{13}
\]

Choose a nonzero smooth shell cutoff in `(mu/r,t/r)` supported near `(a,b)`, with `a_min-b_max>1` and `b_min>0`. Then `eta` ranges in a compact subinterval `[eta_-,eta_+]` of `(0,1)`. Multiply by a nonzero invariant smooth radial cutoff in all eight transverse slow matrices, supported in a Hilbert–Schmidt ball strictly inside their Gram cap, and by an invariant slow Fock vector. Multiplication by any spin-one harmonic of `n`, followed by normalization, gives an actual slow vector `f_r` of positive-volume support in the physical base. It lies in the adjoint slow isotypic subspace, with central `H` character zero.

The invariant shell and transverse cutoff are unchanged in (4). Equations (9)–(11) act on each `(mu,t)` orbit separately and therefore imply

\[
\|f_r\|=1,
\qquad
\langle f_r,Q_{\rm vac}f_r\rangle\ge c_*,
\qquad
c_*:=\frac43\eta_-^2(1-\eta_+^2)^8>0.
\tag{14}
\]

The inherited `SU(2)` Casimir on this slow sector is four. The relative-center coordinates and all slow fermions are retained; using invariant test vectors in those factors does not change the complete trace convention.

The related occupation-form obstruction is immediate on the unrestricted fiber. For an invariant compact slow scalar cutoff `a(B)`, the total-invariant section `a(B)Phi_B tensor Omega_F` satisfies `N_b(B)=N_F^0=0`, but has a nonzero charged slow component by (11). Its slow Casimir form is finite and positive. Thus no form inequality that bounds a strictly positive function of nontrivial slow charge by a function of this actual occupation vanishing at zero can hold on the full residual-invariant reference space. The actual occupation is jointly covariant; it does not commute with the independent slow and fast group actions required in the earlier reference-occupation argument.

## Actual Dirichlet cap transfer

Let `C_tau={Y:sum_mu Y_mu^2<tau^2 I}` be the actual fixed Gram cap. Its real dimension is 32, it is convex and invariant, and it contains the Hilbert–Schmidt ball of radius `tau`. Let `H_b,r^D` be the oscillator Dirichlet operator on this cap, and let

\[
N_{b,r}^{\rm D}=H_{b,r}^{\rm D}-E_0(r),
\qquad
\delta_r=\inf\operatorname{spec}N_{b,r}^{\rm D}\ge0,
\qquad
\gamma=a_{\min}-b_{\max}>1.
\tag{15}
\]

Here `E_0(r)=16 mu` at each background, and `gamma r` is a uniform lower bound on every oscillator frequency over the shell. Distinguish the full normalized Gaussian `Phi_r`, a cutoff trial vector `chi Phi_r`, and the normalized positive Dirichlet ground vector `Phi_r^D`, extended by zero to the full fast space.

Choose a real smooth radial cutoff equal to one for `|Y|<=tau/2`, supported strictly in `|Y|<tau`, with `|grad chi|<=8/tau`. A Gaussian exponential-moment bound gives

\[
q_r:=\int_{|Y|\ge\tau/2}|\Phi_r(Y)|^2\,dY
\le2^{16}\exp\!\left[-\frac{N\gamma r\tau^2}{8}\right].
\tag{16}
\]

For example, use the exponential parameter `N gamma r/2`; its Gaussian moment is at most `2^16`. The exact oscillator ground-state identity then yields, whenever the displayed upper bound on `q_r` is less than one,

\[
0\le\delta_r
\le
\frac{\int|\nabla\chi|^2|\Phi_r|^2}{2N\int\chi^2|\Phi_r|^2}
\le\frac{32}{N\tau^2}\frac{q_r}{1-q_r}.
\tag{17}
\]

This is a uniform estimate on the actual cap, not a statement that the unrestricted Gaussian satisfies its Dirichlet condition.

The full oscillator excitation has gap at least `gamma r`. Zero extension of `Phi_r^D` lies in its quadratic-form domain and has excitation energy `delta_r`, so

\[
1-|\langle\Phi_r,\Phi_r^{\rm D}\rangle|^2
\le\frac{\delta_r}{\gamma r},
\qquad
\|\Pi_r^{\rm D}-\Pi_r\|_1
\le2\sqrt{\frac{\delta_r}{\gamma r}}.
\tag{18}
\]

The Dirichlet ground is simple and positive. Since the cap is invariant, its positive normalization is covariant under `H`.

Dirichlet min–max bounds every ordered cap eigenvalue from below by the corresponding unrestricted eigenvalue. Thus the excited capped heat trace, after the unrestricted zero-point subtraction, is at most

\[
\sum_{j\ge1}e^{-\beta\varepsilon_{j,r}^{\rm D}}
\le (1-e^{-\beta\gamma r})^{-32}-1.
\tag{19}
\]

Combining its true ground contribution with (17)–(19) proves the trace-norm estimate, on the full fiber after zero extension,

\[
\left\|e^{-\beta N_{b,r}^{\rm D}}-\Pi_r\right\|_1
\le
\beta\delta_r
+2\sqrt{\frac{\delta_r}{\gamma r}}
+(1-e^{-\beta\gamma r})^{-32}-1
=:\epsilon_{b,r}.
\tag{20}
\]

There is no subtraction of the true Dirichlet ground energy in this formula. With the fixed fermion penalty, the corresponding full fast error is bounded by

\[
\epsilon_r
:=\epsilon_{b,r}
+(1-e^{-\beta\gamma r})^{-32}
\bigl[(1+e^{-\beta\theta r})^{32}-1\bigr].
\tag{21}
\]

At fixed `beta,tau,theta>0`, it tends to zero uniformly on the shell as `r` grows.

Let `Q_(beta,r)^D` be (2) for this actual cap. Its fast heat operator is extended by zero when compared to the unrestricted vacuum projection. Both fields remain jointly covariant. For their difference `Delta`, `P_H` commutes with `Delta`, and hence `|P_H Delta|<=|Delta|`. Taking the positive partial traces and using the uniform fiber trace-norm bound gives

\[
\|Q_{\beta,r}^{\rm D}-Q_{\rm vac}\|
\le\epsilon_r,
\qquad
\langle f_r,Q_{\beta,r}^{\rm D}f_r\rangle
\ge c_*-\epsilon_r.
\tag{22}
\]

Here the norm may be restricted to the invariant shell; no bound on backgrounds outside that shell is required. The positive-volume test vectors from (14) are inside the actual slow domain. In particular, their adjoint contribution is at least `c_*/2` for sufficiently large `r`.

## Precise failed criterion and cap scaling

Let `P_s` be a representation penalty with positive value `p_adj` on the adjoint slow type. Equations (14) and (22) rule out an operator criterion of the form

\[
Q_{\beta,r}^{\rm D}
\le A_{\beta,r}\,e^{-c\beta rP_s},
\qquad c>0,
\qquad \log A_{\beta,r}=o(\beta r),
\tag{23}
\]

uniformly in the unbounded axial backgrounds of this complete-block family, at fixed positive `beta,tau,theta`. The same criterion fails on the unrestricted fiber for all caps removed. Testing (23) on `f_r` would bound a positive constant by `A_(beta,r) exp(-c beta r p_adj)`, which tends to zero.

The actual-cap argument also works with `tau_r=r^(-a)` for `0<a<1/2`: the right side of (17) tends to zero exponentially faster than its polynomial prefactor. Such caps shrink while the scalar allowances from the complete-block heat theorem, normalized by `N^2`, tend to zero. Thus the obstruction is compatible with a shrinking, low-allowance cap family; it does not require large fast excursions.

For the distinct scaling `tau_r=ell/sqrt(r)` at fixed finite `ell`, simultaneous oscillator dilation gives instead

\[
N_{b,r}^{\rm D}\simeq rN_{b,1}^{\rm D,\mathcal C_\ell},
\qquad
\delta_r=r\delta_\ell,
\qquad \delta_\ell>0.
\tag{24}
\]

Consequently the nondecay conclusion (22) does not follow at fixed `ell`. As `ell` increases, `delta_ell` tends to zero and the corresponding vacuum adjoint coefficient tends to (11), so this construction also prevents an `ell`-independent positive charge exponent obtained solely from this cap shift. A useful charge estimate at one specified finite `ell` is not disproved here.

## Comparison with prior charge result

The reference occupation in [cluster charge control](../work/cluster-charge-control.md#reference-oscillator) uses one frequency per block pair depending on scalar centers, with an invariant vacuum and a fixed excitation representation. Its slow Casimir and reference number commute, and total invariance then transfers a genuine tensor-degree bound to slow charge. Replacing the actual anisotropic oscillator by that reference costs a term controlled by internal longitudinal amplitude. The present example takes that amplitude proportional to the gap, so its Gaussian anisotropy stays fixed. It identifies precisely why omitting that replacement and its cost loses the representation conclusion. For small relative anisotropy, (11) begins at order `(internal axial amplitude/gap)^2`, rather than an exponential in the gap.

The [charge-amplitude theorem](../work/charge-amplitude-control.md) controls a charge-aligned multiplier after a valid charge penalty is available. It explicitly leaves external zero-weight channels open. The spin-one spherical sector used here is a stabilizer-neutral channel; the present construction neither contradicts that theorem nor supplies its missing charged heat comparison.

The [bounded charge-to-singlet theorem](../work/bounded-charge-singlet.md) uses a symmetric bounded internal domain and pays its explicit amplitude-dependent Yukawa cost. No such bounded-amplitude hypothesis is imposed on the axial family tested in (23). The current obstruction does not invalidate that result.

An invariant reference boson vacuum, together with an occupation commuting with the separate residual actions and whose degree sectors carry the prescribed fixed tensor powers, remains a sufficient kinematic premise for the earlier charge argument. The actual covariant vacuum line fails that premise. A weaker estimate that includes slow kinetic energy, a controlled internal-amplitude replacement, or the actual slow Gibbs weighting remains possible. The states in (14) have axial radius of order `r` at fixed rank and can be expensive under the physical slow regulator. This note proves no failure of a Gibbs-weighted trace estimate, a global physical heat bound, a mass-removal limit, or the requested low-temperature law.
