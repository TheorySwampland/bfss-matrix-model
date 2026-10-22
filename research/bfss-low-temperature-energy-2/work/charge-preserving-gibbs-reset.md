# Charge preserving Gibbs reset

A conditional thermal reset can preserve the physical joint charge, the actual slow marginal, and its charge distribution. Gibbs minimality then bounds its relative entropy by an interaction energy difference, without an operator norm estimate on the interaction. A warmer reset also controls fast excitation energy. The reference energy retains the excitation required by the actual fast charge; arbitrary charged slow sectors do not permit that term to be discarded.

For the balanced oscillator pair, the charge floor can be separated explicitly. The actual surplus occupation above \(|G|\) is bounded by the reset relative entropy and an exponentially small thermal term. These are equal-time estimates. A comparison with the interacting thermal Liouvillian requires a separate commutator estimate.

## Physical reset

Let a joint abelian charge constraint give the physical Hilbert space

\[
\mathcal H_{\mathrm{phys}}
=\bigoplus_q\mathcal H_{f,q}\otimes\mathcal H_{s,-q}.
\tag{1}
\]

The charge label may be a vector. Suppose \(K\ge0\) and \(H_s\) act on the fast and slow factors respectively and preserve their charges. Let

\[
H=K+H_s+V,\qquad
\rho=Z^{-1}e^{-\beta H}\big|_{\mathcal H_{\mathrm{phys}}}.
\tag{2}
\]

The interaction need only preserve total charge; it may mix different summands in (1). Assume the traces and energy and entropy quantities used below are finite. The same argument first applies to finite truncations whenever an infinite-dimensional application needs a limiting construction.

For any density matrix \(\omega\) on (1), define

\[
\omega_{s,q}=\operatorname{Tr}_{f,q}(P_q\omega P_q),
\qquad p_q=\operatorname{Tr}\omega_{s,q},
\tag{3}
\]

where \(\omega_{s,q}\) is unnormalized. For \(t>0\), set

\[
\begin{aligned}
z_q(t)&=\operatorname{Tr}_{f,q}e^{-\beta tK_q},&
\gamma_{t,q}&=z_q(t)^{-1}e^{-\beta tK_q},\\
\mathcal R_t\omega&=\bigoplus_q\gamma_{t,q}\otimes\omega_{s,q},&
\kappa_t(\omega)&=\sum_qp_q\operatorname{Tr}(\gamma_{t,q}K_q).
\end{aligned}
\tag{4}
\]

The reset preserves the slow marginal, every \(p_q\), and the physical joint constraint. It removes fast–slow correlations within each sector and coherences between different fast charges. It does not require those coherences to vanish in \(\omega\).

Writing

\[
F_t(\eta)=\operatorname{Tr}\eta(tK+H_s)-\beta^{-1}S(\eta),
\]

the logarithm of the block diagonal reset state gives the exact identity

\[
\boxed{
F_t(\omega)-F_t(\mathcal R_t\omega)
=\beta^{-1}D(\omega\Vert\mathcal R_t\omega).
}
\tag{5}
\]

Indeed,

\[
\begin{aligned}
S(\mathcal R_t\omega)
&=H(p)+\sum_qp_q\bigl[S(\gamma_{t,q})+S(\omega_{s,q}/p_q)\bigr],\\
D(\omega\Vert\mathcal R_t\omega)
&=\beta t\bigl[\operatorname{Tr}(\omega K)-\kappa_t(\omega)\bigr]
-S(\omega)+S(\mathcal R_t\omega).
\end{aligned}
\tag{6}
\]

Zero-weight sectors are omitted. The second line includes the entropy cost of the discarded charge coherence. All slow energy terms cancel because their marginal is preserved.

## Interacting Gibbs bound

For the actual Gibbs state (2), Gibbs minimality and (5) imply

\[
\boxed{
(1-t)\bigl[\langle K\rangle_\rho-\kappa_t(\rho)\bigr]
+\beta^{-1}D(\rho\Vert\mathcal R_t\rho)
\le\langle V\rangle_{\mathcal R_t\rho}-\langle V\rangle_\rho.
}
\tag{7}
\]

This is valid for every \(t>0\); a positive coefficient for excitation control will require \(t<1\). Suppose, as quadratic forms on the same physical space,

\[
-\varepsilon K-\frac{C}{r^2}
\le V\le
\varepsilon K+\frac{C}{r^2},
\qquad C\ge0,
\tag{8}
\]

where \(C\) is a slow operator. Since its expectation is reset invariant, (7) gives

\[
\boxed{
(1-t-\varepsilon)\langle K\rangle_\rho
+\beta^{-1}D(\rho\Vert\mathcal R_t\rho)
\le(1-t+\varepsilon)\kappa_t(\rho)
+\frac{2\langle C\rangle_\rho}{r^2}.
}
\tag{9}
\]

Thus \(0<t<1-\varepsilon\), together with \(K\ge rN_{\mathrm{exc}}\), yields an actual occupation bound. Its reference term depends on the actual charge weights \(p_q\), not on the slow Hilbert-space dimension or an extensive norm of \(V\).

At \(t=1\), retain only the entropy statement:

\[
D(\rho\Vert\mathcal R_1\rho)
\le\beta\varepsilon\bigl[\langle K\rangle_\rho+\kappa_1(\rho)\bigr]
+\frac{2\beta\langle C\rangle_\rho}{r^2}.
\tag{10}
\]

If an additional algebraic argument proves \(\langle V\rangle_{\mathcal R_1\rho}=0\), the stronger result is

\[
D(\rho\Vert\mathcal R_1\rho)
\le\beta\varepsilon\langle K\rangle_\rho
+\frac{\beta\langle C\rangle_\rho}{r^2}.
\tag{11}
\]

For example, when the form bound is available for every \(\varepsilon>0\) with \(C=C_*/\varepsilon\), optimizing (11) gives

\[
D(\rho\Vert\mathcal R_1\rho)
\le\frac{2\beta}{r}
\sqrt{\langle C_*\rangle_\rho\langle K\rangle_\rho}.
\tag{12}
\]

The vanishing reset expectation in (11) is a separate hypothesis. Charge preservation alone does not imply it.

For a general normalized \(\omega\), rather than the Gibbs state, the right-hand side of (7) acquires the explicit defect

\[
\beta^{-1}D(\omega\Vert\rho).
\tag{13}
\]

To see this, use \(F_H(\omega)-F_H(\rho)=\beta^{-1}D(\omega\Vert\rho)\) and \(F_H(\mathcal R_t\omega)\ge F_H(\rho)\). Equations (9)–(11) inherit the same additive defect in energy or entropy units. A normalized localization of a Gibbs state is not automatically another Gibbs state; a useful localization argument must control its reset free-energy defect.

For an actual localized branch \(\eta=f\rho f\), the subsequent [local thermal reset](local-thermal-reset.md#conditional-thermal-reset) supplies a sharper construction. A global physical trial state yields the same subnormalized conditional-reset inequalities with only an IMS term and a binary entropy cost. Its physical reset and full energy comparison must still be justified in the chosen geometry.

## Mandatory charge energy

Let

\[
\underline k(q)=\inf\operatorname{spec}K_q.
\]

Necessarily

\[
\kappa_t(\rho)\ge\sum_qp_q\underline k(q).
\tag{14}
\]

Already for \(V=0\), the physical decoupled Gibbs state has

\[
p_q^{(0)}=
\frac{z_q(1)c_{-q}}{\sum_a z_a(1)c_{-a}},
\qquad
c_{-q}=\operatorname{Tr}_{s,-q}e^{-\beta H_s}.
\tag{15}
\]

Its fast marginal is proportional to \(\bigoplus_q c_{-q}e^{-\beta K_q}\). No bound on \(c_{-q}/c_0\) follows from total-charge invariance. In particular, the reset in (4) does not remove excitation required to compensate a slow charge. The [joint Cartan extension](fast-singlet-resonance.md#conditional-joint-cartan-extension) supplies a thermal occupation bound only with an explicit condition on these coefficients. The [charged Gibbs resonance model](charged-gibbs-resonance.md) exhibits the failure of an unconditional thermal multiplier gain in an actual interacting Gibbs state satisfying a relative form bound.

One can also compare the actual state directly with

\[
\sigma_t=Z_t^{-1}e^{-\beta(tK+H_s)}\big|_{\mathcal H_{\mathrm{phys}}}.
\]

The same Gibbs variational argument gives

\[
\boxed{
(1-t-\varepsilon)\langle K\rangle_\rho
+\beta^{-1}D(\rho\Vert\sigma_t)
\le(1-t+\varepsilon)\langle K\rangle_{\sigma_t}
+\frac{\langle C\rangle_\rho+\langle C\rangle_{\sigma_t}}{r^2}.
}
\tag{16}
\]

This version changes the slow marginal and therefore retains its reference expectation of \(C\). Its charge probabilities are proportional to \(z_q(t)c_{-q}\), so the same charge-weight issue remains explicit.

For the balanced oscillator pair below, if \(0\le c_{-q}\le c_0\) and \(c_0>0\), let \(y_t=e^{-\beta tr}\). Summing the unrestricted pair trace and using that \(u/(e^{\beta tu}-1)\) decreases with \(u>0\) gives

\[
\frac{\langle K\rangle_{\sigma_t}}r
\le\frac{4y_t(1+y_t)}{(1-y_t)^3}.
\]

Consequently (16) proves the interacting sufficient bound

\[
\langle N_{\mathrm{exc}}\rangle_\rho
\le
\frac{1-t+\varepsilon}{1-t-\varepsilon}
\frac{4y_t(1+y_t)}{(1-y_t)^3}
+\frac{\langle C\rangle_\rho+\langle C\rangle_{\sigma_t}}
{(1-t-\varepsilon)r^3}.
\tag{17}
\]

The coefficient hypothesis and the expectation of \(C\) must be established for a physical application; they are not consequences of (8).

## Oscillator surplus above charge

Use the balanced charged pair from [fast singlet resonance](fast-singlet-resonance.md#physical-pair), without projecting the pair's own charge to zero:

\[
\begin{aligned}
K&=\Omega N_b+rN_f,&\Omega&=\sqrt{r^2+s},\\
N_{\mathrm{exc}}&=N_b+N_f,&
G&=N_{a+}-N_{a-}+N_{f+}-N_{f-}.
\end{aligned}
\tag{18}
\]

The pair may carry any integer charge compensated by an arbitrary slow sector. A common scalar ground-energy shift does not affect this conditional reset or normalized expectations. Put

\[
x=e^{-\beta\Omega},\qquad y=e^{-\beta r},\qquad 0<x\le y<1.
\]

Directly summing boson occupations in each of the four fermion sectors gives

\[
z_g(1)=
\begin{cases}
\displaystyle\frac{1+y^2+2xy}{1-x^2},&g=0,\\[6pt]
\displaystyle\frac{x^{|g|-1}(x+y)(1+xy)}{1-x^2},&g\ne0.
\end{cases}
\tag{19}
\]

For every occupation basis vector, \(N_{\mathrm{exc}}\ge|G|\). Let

\[
L=N_{\mathrm{exc}}-|G|\ge0.
\]

For a fixed charge \(g\) and \(0<\lambda<\beta r\), replacing \(x,y\) by \(xe^\lambda,ye^\lambda\) in (19) gives the exact generating function

\[
\operatorname{Tr}(\gamma_{1,g}e^{\lambda L})
=\frac{1+a_ge^{2\lambda}}{1+a_g}
\frac{1-x^2}{1-x^2e^{2\lambda}},
\qquad
a_g=
\begin{cases}
y^2+2xy,&g=0,\\
xy,&g\ne0.
\end{cases}
\tag{20}
\]

Take \(\lambda=\beta r/2\). The first ratio has logarithm at most \(a_g(y^{-1}-1)\le3y(1-y)\). The second has logarithm at most

\[
\frac{x^2(y^{-1}-1)}{1-x^2/y}\le y.
\]

Thus, uniformly in every integer charge,

\[
\boxed{
\log\operatorname{Tr}(\gamma_{1,g}e^{\beta rL/2})
\le4e^{-\beta r}.
}
\tag{21}
\]

Since \(L\) commutes with the reference reset, the relative-entropy variational inequality and (21) apply to any physical \(\omega\), including charge coherences:

\[
\boxed{
\langle N_{\mathrm{exc}}-|G|\rangle_\omega
\le\frac2{\beta r}
\left[D(\omega\Vert\mathcal R_1\omega)+4e^{-\beta r}\right].
}
\tag{22}
\]

Indeed, the tilted trace is the convex sum over \(p_g\) of the generating functions in (20), so its logarithm is bounded by (21). For the actual Gibbs state under (8), (10) gives the concrete consequence

\[
\boxed{
\langle N_{\mathrm{exc}}-|G|\rangle_\rho
\le\frac{2\varepsilon}{r}
\left[\langle K\rangle_\rho+\kappa_1(\rho)\right]
+\frac{4\langle C\rangle_\rho}{r^3}
+\frac{8e^{-\beta r}}{\beta r}.
}
\tag{23}
\]

When the reset kills the interaction and the optimized bound (12) applies, the first two errors in (23) can instead be replaced by

\[
\frac4{r^2}\sqrt{\langle C_*\rangle_\rho\langle K\rangle_\rho}.
\tag{24}
\]

This exposes the fast-energy dependence of the interaction error without claiming a small probability of the entire fast vacuum. The remaining charge term \(\langle|G|\rangle\) is indispensable.

## Reference energy in actual units

For this pair, the reference energy in (23) can itself be bounded by the actual energy, with no condition on the slow charge distribution. The sector minima are

\[
\underline k(0)=0,\qquad
\underline k(g)=\Omega(|g|-1)+r\quad(g\ne0).
\tag{24a}
\]

For \(g\ne0\), logarithmic differentiation of (19) gives

\[
\operatorname{Tr}(\gamma_{1,g}K)-\underline k(g)
=\frac{(\Omega-r)x}{x+y}
+\frac{(\Omega+r)xy}{1+xy}
+\frac{2\Omega x^2}{1-x^2}
\le\frac{\Omega-r}{2}+\frac{4\Omega y^2}{1-y^2}.
\]

For \(g=0\), use \(K\le\Omega N_{\mathrm{exc}}\) and the explicit occupation derivative of (19) to obtain

\[
\operatorname{Tr}(\gamma_{1,0}K)
\le\frac{8\Omega y^2}{1-y^2}.
\]

Define

\[
\Delta_\beta(r,s)
=\frac{\Omega-r}{2}+\frac{8\Omega}{e^{2\beta r}-1}.
\]

Since \(\langle K\rangle_\omega\ge\sum_gp_g\underline k(g)\), including for charge coherences, these estimates prove

\[
\boxed{
\kappa_1(\omega)\le\langle K\rangle_\omega+\Delta_\beta(r,s).
}
\tag{24b}
\]

Combining (10), (22), and (24b) supplies a version of (23) entirely in actual energy units:

\[
\boxed{
\langle N_{\mathrm{exc}}-|G|\rangle_\rho
\le\frac{2\varepsilon}{r}
\left[2\langle K\rangle_\rho+\Delta_\beta(r,s)\right]
+\frac{4\langle C\rangle_\rho}{r^3}
+\frac{8e^{-\beta r}}{\beta r}.
}
\tag{24c}
\]

For fixed \(s\), \(\Delta_\beta(r,s)=O(s/r)+O_\beta(re^{-2\beta r})\) as \(r\to\infty\). The charge floor remains; (24c) controls only the additional occupation.

## Resonant occupation consequence

For the pair's neutral resonant field, the exact CAR identity is

\[
S_{\mathrm{res}}^2=\frac{N_{\mathrm{exc}}}{4\Omega}.
\]

Therefore (22) implies

\[
\boxed{
\langle S_{\mathrm{res}}^2\rangle_\omega
\le\frac{\langle|G|\rangle_\omega}{4\Omega}
+\frac{D(\omega\Vert\mathcal R_1\omega)+4e^{-\beta r}}
{2\beta r\Omega}.
}
\tag{25}
\]

Both terms are meaningful in the actual interacting state. Small surplus occupation leaves a resonant contribution when the slow charge distribution requires fast charge. Moreover, an interacting \([H,S_{\mathrm{res}}]\) need not equal the frozen frequency times \(S_{\mathrm{res}}\). A thermal multiplier estimate must retain that commutator defect and cannot be inferred from (25) alone.

## Actual fermion covariance

There is also an occupation-to-covariance estimate that requires no Gaussian reference. For \(m\) fast complex fermions, use \(2m\) real Majoranas with \(\{\psi_i,\psi_j\}=\delta_{ij}\), and let

\[
C_{ij}=\delta_{ij}-2\operatorname{Tr}(\omega\psi_i\psi_j).
\]

The CAR and positivity give \(-1\le C\le1\). Let \(C_0\) be the covariance of the fast fermion vacuum, and denote the fast compression of \(C\) by \(C_{ff}\). The number-operator identity gives

\[
\operatorname{Tr}(C_{ff}C_0)=2m-4\langle N_f\rangle_\omega.
\]

Since \(C_0^2=1\) and \(\operatorname{Tr}C_{ff}^2\le2m\),

\[
\boxed{
\|C_{ff}-C_0\|_{\mathrm{HS}}^2
\le8\langle N_f\rangle_\omega
\le8\langle N_{\mathrm{exc}}\rangle_\omega.
}
\tag{26}
\]

For the full fast–slow covariance, write its off-diagonal block as \(C_{fs}\). The fast block of \(C^2\le1\), followed by \(\operatorname{Tr}(C_{ff}-C_0)^2\ge0\), gives

\[
\boxed{
\|C_{fs}\|_{\mathrm{HS}}^2
\le\operatorname{Tr}(1-C_{ff}^2)
\le8\langle N_f\rangle_\omega.
}
\tag{27}
\]

Combining these inequalities with (22) or (24c) controls the corresponding covariance norms in terms of actual charge occupation, actual fast energy, and the reset defect. The charge-conditioned reference \(\gamma_{1,g}\) is generally not Gaussian, so this implication does not use the separate Gaussian relative-entropy estimate. A small occupation density gives an averaged covariance estimate; it does not make the total fast-vacuum probability large or bound a covariance multiplied by an arbitrary unbounded current coefficient.
