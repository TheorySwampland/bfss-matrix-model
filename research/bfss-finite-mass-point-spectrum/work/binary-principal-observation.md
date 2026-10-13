# Principal binary observation on the physical low band

## Result

The thin-tube observation estimate extends from the scalar reference oscillator to the actual frozen principal Gaussian. Its bosonic precision may vary with all slow variables, and every fermionic state remains allowed. This extension connects the physical transverse barrier to an occupation-based form estimate for the full interacting Hamiltonian.

Write $N=n+m$, $M=nm$, and retain the exact ordered binary slice and notation of [the scalar observation theorem](binary-thin-observation.md). Let $0\le\chi_s\le1$ be a slow multiplier supported where

$$
d^3\ge128N,\qquad
|u_e|^2\le c_e^2/16,\qquad
|b_\perp|^2\le M/(4d),\qquad
c_e=\sqrt{M/N}\,d.
\tag{1}
$$

Impose in addition the small absolute operator tube of [the principal-band calculation](binary-background-band.md#absolute-operator-tube), with its fixed width chosen sufficiently small. This additional condition is needed: the trace conditions in (1) alone do not guarantee a small operator perturbation at $d^3\asymp N$.

Let $R_b$ be the physical principal Gaussian precision, the positive solution of $R_bG_bR_b=O_b$. Define the dimensionless bosonic number operator

$$
\mathcal N_{R_b}
=\frac12\left(p_t^TR_b^{-1}p_t+t^TR_bt-16M\right),
\qquad P_{\le k}^{R_b}=\mathbf1_{[0,k]}(\mathcal N_{R_b}).
\tag{2}
$$

The projection is tensored with the identity on all Clifford factors. For the actual physical projection $\Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N)$, all sufficiently large $N$, and $k\le M/1000$,

$$
\boxed{
\|P_{\le k}^{R_b}\chi_sU\Pi_{N,b}\|^2
\le2e^{-c_bN^2}+2e^{-M/50}.
}
\tag{3}
$$

Here $U$ is the exact slice unitary, and the gated observation is extended by zero outside its ordered chart. The constant is independent of the fermionic dimension and uniform over every split and all separations permitted by (1). Equation (3) also holds after any pointwise unitary conjugation on the fermionic factors, including a coordinate-dependent first Spin rotation.

This twenty-eighth-batch extension is a derivation from the preceding physical barrier and Gaussian generating function, pending independent review. It proves an actual observation estimate; it does not assert capture by a channel or decide the positive point-spectrum question.

## Precision comparison

On the fixed absolute operator tube, $\|G_b-I\|\le Ca_0^2$ and $\|d^{-2}O_b-I\|\le Ca_0$, with constants independent of rank. Fix $a_0>0$ so small that both differences are at most $1/201$. From $R_bG_bR_b=O_b$ one obtains

$$
d\sqrt{\frac{1-1/201}{1+1/201}}\,I
\le R_b\le
d\sqrt{\frac{1+1/201}{1-1/201}}\,I.
\tag{4}
$$

Indeed, bounds on $G_b$ give scalar multiples of $R_b^2$ above and below $O_b$, and bounds on $O_b$ then give the stated bounds on $R_b^2$. Taking the positive square root proves (4), without assuming that $G_b$ and $O_b$ commute. In particular, with $\beta=99/100$,

$$
\beta dI\le R_b\le\beta^{-1}dI.
\tag{5}
$$

The unitary linear coordinate change $y=R_b^{1/2}t$ identifies (2) with the standard $16M$-dimensional oscillator number operator. This is a fiberwise change only; differentiating it in $b$ is not part of the observation proof. The physical principal excitation form satisfies

$$
H_B^{\rm pr}=\tfrac12a_b^*G_ba_b\ge c d\mathcal N_{R_b},
\qquad a_b=p_t-iR_bt,
\tag{6}
$$

since $\mathcal N_{R_b}=a_b^*R_b^{-1}a_b/2$ and $G_b\ge cdR_b^{-1}$. Thus this dimensionless occupation is also controlled by the actual frozen principal fast form.

## Fast tail

Put $D=16M$ and $\chi_f=\mathbf1_{\{|t|^2\le9M/d\}}$. For $0<q<1$ and $a_q=(1-q)/(1+q)$, the scalar Hermite kernel in the preceding note gives

$$
q^{\mathcal N_{R_b}}(t,t)
=\frac{\det(R_b)^{1/2}}{\pi^{D/2}}
(1-q^2)^{-D/2}e^{-a_qt^TR_bt}.
\tag{7}
$$

After the change $y=R_b^{1/2}t$, the region $1-\chi_f$ is contained in $\{|y|^2>9\beta M\}$. The same scalar trace and Chernoff argument therefore yields

$$
\begin{aligned}
\|(1-\chi_f)P_{\le k}^{R_b}\|^2
&\le q^{-k}\operatorname{Tr}_B\bigl((1-\chi_f)q^{\mathcal N_{R_b}}\bigr)\\
&\le\exp\!\left[-c_\beta(q)M+k\log(1/q)\right],\\
c_\beta(q)
&=9\beta a_q-8-8\log(9\beta a_q/8)+16\log(1-q).
\end{aligned}
\tag{8}
$$

The formula uses $\beta a_q>8/9$. The trace is only over the scalar bosonic fiber; no fermionic dimension enters. The resulting norm estimate tensors with arbitrary ancillary Hilbert spaces and integrates over the slow variables.

Choose $q=1/1024$. For $f(a)=9a-8-8\log(9a/8)$, one has $0\le f'(a)\le1$ on $[8/9,1]$. The previous rational estimate gives $c_1(q)>1/25$, and consequently

$$
c_\beta(q)\ge c_1(q)-(1-\beta)a_q>\frac3{100}.
\tag{9}
$$

Since $\log(1/q)<7$, equations (8)--(9) prove

$$
\boxed{\ \|(1-\chi_f)P_{\le k}^{R_b}\|^2\le e^{-M/50},
\qquad k\le M/1000.\ }
\tag{10}
$$

The geometric calculation in the preceding scalar note depends only on (1), not on the fast precision. It still places $\chi_s\chi_f$ inside the actual transverse barrier and gives $\|\chi_s\chi_fU\Pi_{N,b}\|^2\le e^{-c_bN^2}$. Splitting the observation at $\chi_f$ and using the adjoint of (10) proves (3).

A pointwise fermionic unitary commutes with $\chi_f$ and every slow scalar gate. Its conjugation of $P_{\le k}^{R_b}\otimes I_F$ therefore preserves the fast-tail norm. This proves the stated rotated variant even when the unitary depends on $t$.

## Form consequence

The all-vector lower estimate in [the absolute-width calculation](binary-background-band.md#absolute-width-complement), with its occupation dependence retained in [the enlarged-band theorem](binary-interacting-band.md#all-vector-form), yields on a slow annulus $d\in[d_0,2d_0]$

$$
q_H[w]\ge c_0d_0\langle w,\mathcal N_{R_b}w\rangle
-C_0\lambda Md_0\|w\|^2,
\qquad \lambda=N/d_0^3,
\tag{11}
$$

provided $\lambda$ is small enough for the retained child coefficients to be nonnegative. Equation (11) follows by retaining the bosonic term in the original factorization; it is not a comparison of the parent spectral measure with a product spectral measure. It holds first on the slow Dirichlet physical core and then on its form closure. Arbitrary fast occupations and slow momenta remain present. The retained center and child forms and the quartic potential have merely been dropped here because they are nonnegative.

Let $k=\lfloor M/1000\rfloor$ and abbreviate the right side of (3) by $\delta_{N,M}^2$. Whenever $w=\chi_sU\psi$ belongs to the local form domain and $\psi\in\operatorname{Ran}\Pi_{N,b}$, spectral decomposition of $\mathcal N_{R_b}$ gives

$$
q_H[w]\ge
\left[c_0(k+1)-C_0\lambda M\right]d_0\|w\|^2
-c_0(k+1)d_0\delta_{N,M}^2\|\psi\|^2.
\tag{12}
$$

Choose the fixed separation constant so large that $C_0\lambda\le c_0/2000$. Since $k+1\ge M/1000$ and $M\ge1$, (12) implies, with universal positive constants,

$$
\boxed{
q_H[\chi_sU\psi]\ge cMd_0\|\chi_sU\psi\|^2
-CMd_0\delta_{N,M}^2\|\psi\|^2.
}
\tag{13}
$$

Equation (13) is a coercive statement for localized vectors coming from the actual low spectral subspace. It is not a Dirichlet gap for every vector in that slow tube: the small low-occupation overlap uses the parent spectral premise. Taking scalar IMS against $H\psi$ must preserve this distinction.

## Localization interface

To turn (13) into an unfiltered estimate for $\chi_sU\Pi_{N,b}$, one must control the physical gradient of the slow gate. The exact slice adds the missing-momentum contribution $B\nabla_b\chi_s$, so an ordinary bound on $\nabla_b\chi_s$ alone is insufficient. In particular the fast coordinate is unbounded on the slow support. The derivative error has a term proportional to $|t|^2/d_0^2$ and requires the local number form in (11), nested gates, or an equivalent local moment estimate. The earlier [entire-fast-fiber localization argument](channel-localization.md) supplies a framework for this step.

The companion [unfiltered localization theorem](binary-thin-localization.md) now completes that IMS/domain step. A longitudinal wedge gives the required actual local fast moment, and the operator-norm iteration through fixed slow collars proves $\|\mathbf1_DU\Pi_{N,b}\|^2\le Ce^{-c\min(M,d_0^3)}$ for $d_0^3\ge C_*N$. The operator-width gate is included in the collar count. Thus (3) and (13) supply inputs to an actual unfiltered parent observation. None of these local thin-tube estimates controls all broader child backgrounds or supplies an exact positive spectral atom.
