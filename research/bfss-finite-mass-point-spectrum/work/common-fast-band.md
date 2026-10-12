# Smooth common fast band

## Result

The low-energy fast ground band admits a smooth reduction shared by all sixteen physical charges. A scalar cutoff inside a larger simple-eigenvalue region removes the rank jump. Its transition source has a three-halves radial weight on actual localized states. The new fast-charge columns and feedback rows are controlled by a quadratic internal-curvature bound for the frozen ground energy.

The subsequent [common frame connection](common-frame-connection.md) assembles this band into sixteen self-adjoint global coefficient charges, proves analysis and synthesis estimates on their actual form domains, and controls the complete three-halves weighted source, including the original scalar partition. Its [bounded compatibility comparison](compatible-form-comparison.md) retains the core and nonlocal Gram kernel on an ordinary closed form domain. The local band by itself does not imply free propagation or exact coefficient supersymmetry.

The construction uses the exact binary ordered slice of [Ordered block Schur form](block-schur.md). Write

$$
D_\alpha=E_\alpha+D^s_\alpha+\mathcal R_\alpha,
\qquad
\mathcal R_\alpha=\mathcal B_{2,\alpha}
+\sum_{\mu\perp e}C_{\alpha\mu}p_{b_\mu}
+\mathcal C_{3,\alpha},
\tag{1}
$$

and retain the notation

$$
B=\|b\|,\quad g=\operatorname{gap}(b_e),\quad
\rho=1+B/g,\quad n=8\dim\mathfrak n,\quad
\ell=9\dim\mathfrak k_0.
\tag{2}
$$

All root estimates below hold on $B\ge R$, $g\ge B/(16N^{3/2})$. The original localized vector is supported in a fixed fast tube $|t|<h$. Constants may depend on that fixed $h$. No smallness of the internal block Hamiltonian is assumed.

Let

$$
H_f=\frac1{16}\sum_{\alpha=1}^{16}E_\alpha^2,
\qquad e_0=\lambda_1(H_f),\qquad
\delta_0(b)=cB/N^{9/2},
\tag{3}
$$

where the absolute $c$ is chosen below the proved selected-charge gap. Then:

* A smooth common ground projection $P$ exists on $\{e_0<\delta_0/20\}$. A smooth cutoff equal to one on $e_0\le\delta_0/32$ and zero on $e_0\ge\delta_0/24$ makes the band reduction globally smooth on the ordered root domain.
* Its first two projection derivatives are bounded by $CN^{25/4}/B$ and $CN^{25/2}/B^2$. A single smooth equivariant phase gives ordinary physical slow coefficients for all sixteen charges.
* On every ordered background, not only in the simple region,

$$
\boxed{\quad e_0(b)\le CN^{65/2}\frac{\delta_b^2}{B^3},
\qquad \delta_b^2=\sum_{i<j}\|[b_i,b_j]\|^2.\quad}
\tag{4}
$$

* Consequently the new common fast feedback has a three-halves weighted bound, and the common fast normal columns have a first-power weighted bound on actual retained states. Both use existing curvature budgets and require no positive radius moment of the retained coefficient.

The reduction gives simultaneous, sourced physical charge equations. It does not assert that the compressed charges themselves satisfy the supersymmetry algebra. Their exact algebraic defect is the pairing of their normal columns. The original geometric localization source remains present.

## Simple collar and cutoff

Fix one admissible selected spinor $v_*$, and let $P_*=|\chi_*\rangle\langle\chi_*|$ be its exact even neutral line in the established homogeneous equivariant phase. Set

$$
\Gamma(b)=c_1g/\rho^2\le\operatorname{gap}(E_{v_*}^2),
\qquad \delta_0\le\Gamma.
\tag{5}
$$

The selected-charge inequality gives $H_f\ge\Gamma(1-P_*)/16$. Thus $\lambda_2(H_f)\ge\Gamma/16$. On

$$
U_{20}=\{b:e_0(b)<\delta_0(b)/20\},
\tag{6}
$$

the ground state is simple and

$$
\Delta:=\lambda_2-e_0\ge\Gamma/80,
\qquad e_0/\Delta\le4,
\qquad \|P\chi_*\|^2>1/5.
\tag{7}
$$

The projection $P$ is the spectral projection of $H_f$, independent of the spinor basis used in (3). Its parity and central character are even and neutral because its nonzero overlap with $P_*$ forces those characters. Define one shared phase by

$$
\chi(b)=\frac{P(b)\chi_*(b)}{\|P(b)\chi_*(b)\|},
\qquad J(b)\eta=\chi(b)\eta.
\tag{8}
$$

It is smooth and residual-gauge equivariant on $U_{20}$. Fixing $v_*$ fixes a scalar phase for the entire reduction; the supercharge subsequently projected need not be $v_*$. A different phase conjugates all reduced equations by the same scalar unitary. The spectral reduction itself is spinor independent.

Choose $f\in C^\infty([0,\infty))$, $0\le f\le1$, with

$$
f(r)=1\quad(r\le1/32),\qquad
f(r)=0\quad(r\ge1/24),\qquad r=e_0/\delta_0,
\tag{9}
$$

and put $\sigma(b)=f(r(b))$ on $U_{20}$. Extend $\sigma$, $\sigma P$, and $\sigma\chi$ by zero outside $U_{20}$. These extensions are smooth: their zero collar lies strictly inside the simple region. Neither differentiating a discontinuous rank-zero continuation nor assuming an everywhere-simple ground line is necessary. The [seventy-fold neutral ground example](common-fast-ground-degeneracy.md) is compatible with this construction.

The common extraction is

$$
\mathcal T u=\sigma J^*u.
\tag{10}
$$

It is a contraction. Equivariance of $\chi$ and gauge invariance of $\sigma$ make $\mathcal T u$ an ordinary physical slow coefficient whenever $u$ is physical.

## Parameter estimate

Keep a local lower gap $g$ fixed while differentiating, and put

$$
\mathcal O_g=1+g|t|^2+g^{-1}|p_t|^2.
\tag{11}
$$

For slow Hilbert--Schmidt directions $h_1,\ldots,h_j$, the common projection satisfies, for every fixed nonnegative integer $m$ and $j=0,1,2$,

$$
\boxed{
\|\mathcal O_g^{m/2}\partial_{h_1}\cdots\partial_{h_j}P\|
\le C_m n^{(m+j)/2}\rho^{m/2+5j/2}g^{-j}
\prod_a|h_a|.
}
\tag{12}
$$

The shared section has the conservative phase-sensitive bound

$$
\boxed{
\|\mathcal O_g^{m/2}\partial_{h_1}\cdots\partial_{h_j}\chi\|
\le C_m(n\rho)^{m/2}
\left(\frac{n\rho^7}{g}\right)^j\prod_a|h_a|.
}
\tag{13}
$$

Its normal derivative is sharper: $(1-P)\partial_h\chi=(\partial_hP)\chi$, so (12) applies without the phase cost. The frozen ground energy obeys

$$
|\partial_he_0|\le C\rho^{3/2}\sqrt{ne_0/g}\,|h|,
\qquad
|\partial_h\partial_ke_0|\le Cn\rho^3g^{-1}|h||k|.
\tag{14}
$$

In root variables these imply

| Quantity | Bound |
| --- | ---: |
| $\|dP\|$ and $\lvert dr\rvert$ | $CN^{25/4}/B$ |
| $\|d^2P\|$ and $\lvert d^2r\rvert$ | $CN^{25/2}/B^2$ |
| $\|d\chi\|$ | $CN^{14}/B$ |
| $\|d^2\chi\|$ | $CN^{28}/B^2$ |
| $\lvert de_0\rvert$ | $CN^{7/4}$ |
| $\lvert d^2e_0\rvert$ | $CN^8/B$ |

The same projection powers hold for $d(\sigma P)$ and $d^2(\sigma P)$; the section powers hold for $\sigma\chi$. In particular,

$$
|d\sigma|\le CN^{25/4}B^{-1}\mathbf1_{\rm tr},
\qquad
|d^2\sigma|\le CN^{25/2}B^{-2}\mathbf1_{\rm tr},
\tag{15}
$$

where $\mathrm{tr}=\{1/32\le r\le1/24\}$.

Here is a derivation that does not choose smooth individual oscillator eigenvectors. Put $T=(E_\alpha/4)_{\alpha=1}^{16}$, so $H_f=T^*T$. In the scaled variables $(p_t/\sqrt g,\sqrt g\,t)$, the averaged bosonic quadratic matrix lies between $I$ and $C\rho^2I$. Its ground covariance is at most $C\rho I$, its normal transformation has norm at most $C\sqrt\rho$, and every bosonic frequency is at least $g$. Therefore $H_f-e_0\ge g\mathcal N_b$. Differentiating the linear charge coefficients gives

$$
\|T_hu\|^2
\le\frac{C\rho^3|h|^2}{g}
\left(\langle u,\mathcal N_bu\rangle+n\|u\|^2\right)
\le a_h^2\langle u,H_fu\rangle+b_h^2\|u\|^2,
\tag{16}
$$

where $a_h=C\rho^{3/2}|h|/g$ and $b_h=C\sqrt n\rho^{3/2}|h|/\sqrt g$. The corresponding coefficients for $T_{hk}$ acquire $C|k|/g$.

Set $A=H_f-e_0+\Delta$ and $\kappa_h=a_h+b_h/\sqrt\Delta$. The factorization and (7) give

$$
\|A^{-1/2}(H_f)_hA^{-1/2}\|\le C\kappa_h,
\qquad
\|A^{-1/2}(H_f)_{hk}A^{-1/2}\|
\le C(\kappa_{hk}+\kappa_h\kappa_k).
\tag{17}
$$

On the fixed local contour $|z-e_0|=\Delta/2$, the normalized resolvent $A^{1/2}(H_f-z)^{-1}A^{1/2}$ is uniformly bounded, and each endpoint with one $A^{1/2}$ costs $C/\sqrt\Delta$. Differentiating the Riesz projection gives $P_h=O(\kappa_h)$ and $P_{hk}=O(\kappa_{hk}+\kappa_h\kappa_k)$; the contour length cancels the endpoint inverse-gap factors. Since $\Delta\ge cg/\rho^2$, this proves (12) at $m=0$ on the common local oscillator form domain.

The differentiated quadratic Hamiltonian changes frozen total occupation by at most two, while the reduced resolvent preserves occupation. The ranges of $P$, $P_h$, and $P_{hk}$ lie in occupation at most zero, two, and four. The covariance bound supplies the additional moment factor $(n\rho)^{m/2}$ in (12). In (8), the moment operator falls on $P$ or its derivatives; only unweighted selected-section derivatives are needed for (13).

Hellmann--Feynman gives $(e_0)_h=2\operatorname{Re}\langle T\chi,T_h\chi\rangle$, proving the first part of (14). With $R_f=(1-P)(H_f-e_0)^{-1}(1-P)$, the second derivative contains the direct terms $2\operatorname{Re}\langle T_h\chi,T_k\chi\rangle$ and $2\operatorname{Re}\langle T\chi,T_{hk}\chi\rangle$, minus

$$
2\operatorname{Re}\langle R_f^{1/2}(1-P)(H_f)_h\chi,
R_f^{1/2}(1-P)(H_f)_k\chi\rangle.
\tag{18}
$$

Equation (16) gives

$$
\|R_f^{1/2}(1-P)(H_f)_h\chi\|
\le\sqrt{1+e_0/\Delta}\,\|T_h\chi\|
+\sqrt{e_0}\left[a_h^2(1+e_0/\Delta)+b_h^2/\Delta\right]^{1/2}
\le Cb_h.
\tag{19}
$$

This proves the Hessian estimate without an extra inverse $\delta_0$ loss. Finally, $|d\delta_0|/\delta_0\le B^{-1}$ and $|d^2\delta_0|/\delta_0\le CB^{-2}$ yield the bounds for $r$ and the cutoff.

## Curvature of the frozen ground energy

The quadratic curvature estimate (4) follows from an off-diagonal frozen-charge identity. It is stronger than a bound obtained only by approximating $b$ by a commuting tuple.

Write $K_v=D^{s,\mathrm{kin}}_v$, $M_v=D^{s,\mathrm{curv}}_v$, and $S_v=\mathcal B_{2,v}+\mathcal C_{3,v}$. Under the simultaneous change $b\mapsto\lambda b$, $t\mapsto\lambda^{-1/2}t$, the exact sliced charge has degrees

$$
D_v(\lambda)=\lambda^2M_v+\lambda^{1/2}E_v
+\lambda^{-1}(K_v+S_v)+\lambda^{-5/2}\sum_\mu C_{v\mu}p_{b_\mu}.
\tag{20}
$$

For $v\perp w$, the coefficient of $\lambda$ in the full physical anticommutator vanishes. The canonical slow mixed anticommutator is the slow Gauss term. Using $G_s+G_f=0$ on physical sections therefore gives, when applied to an equivariant fast section,

$$
\boxed{
\{E_v,E_w\}
=2\sum_i(v^t\gamma^iw)G_f(b_i)
-\{M_v,S_w\}-\{S_v,M_w\}.
}
\tag{21}
$$

For a precise way to obtain the identity needed here, apply the full charge algebra to $\chi_v(b)\eta(b)$, with $\eta$ a gauge-invariant slow bump times a residual-gauge-invariant slow fermion vacuum. The anisotropic scaling in (20) preserves this physical space. Equate the $\lambda$ coefficients. The canonical slow algebra replaces its two mixed kinetic-curvature terms by $G_s(b_i)$, and equivariance replaces that term by $-G_f(b_i)$. No slow derivative of the chosen bump survives. This proves (21) on $\chi_v$ without requiring an off-physical extension of the reduced charge algebra. All remaining terms in (21) are frozen fast operators after the slow Clifford contractions.

Equivariance gives

$$
G_f(b_i)\chi_v=\pm i\,d\chi_v\bigl(([b_i,b_j])_j\bigr).
\tag{22}
$$

The sign depends only on the Gauss convention and does not enter the estimate. The orbital part of $G_f$ is included. The established section derivative and Gaussian moments, together with $\|M_v\|\le C\delta_b$, imply

$$
\|\{E_v,E_w\}\chi_v\|
\le C\frac{\delta_b}{g}(n\rho^7+N^{5/2}).
\tag{23}
$$

Indeed the gauge term costs $Cn\rho^7\delta_b/g$, the $\mathcal B_2$ contractions cost $Cn\rho^2\delta_b/g$, and the $\mathcal C_3$ contractions cost at most $CN^{5/2}\delta_b/g$.

$E_w\chi_v$ has odd fast parity, whereas the full kernel of $E_v$ is the even line $\chi_v$. The selected fast gap therefore gives

$$
\|E_w\chi_v\|
\le\Gamma^{-1/2}\|E_vE_w\chi_v\|
=\Gamma^{-1/2}\|\{E_v,E_w\}\chi_v\|.
\tag{24}
$$

All these expressions are defined on the Gaussian Schwartz core. Extend $v$ to an orthonormal spinor basis, use $E_v\chi_v=0$, and apply the variational principle to $H_f$. Equations (23)--(24) yield the full parameter bound

$$
\boxed{
e_0\le C\frac{\rho^2(n\rho^7+N^{5/2})^2}{g^3}\,\delta_b^2.
}
\tag{25}
$$

Substitution of $g\ge B/(16N^{3/2})$, $\rho\le CN^{3/2}$, and $n\le8N^2$ proves (4). This argument is valid even where $H_f$ has a degenerate ground state; the simple band is used only after this variational estimate.

## Normal fast column

For the common ground section,

$$
\frac1{16}\sum_\alpha\|E_\alpha\chi\|_f^2=e_0.
\tag{26}
$$

Thus the failure of simultaneous annihilation is quantitative. If $\eta=\mathcal Tu$ and

$$
V_1[\eta]=\int\frac{\delta_b^2}{B}|\eta(b)|^2\,db,
\tag{27}
$$

then

$$
\boxed{
\left(\frac1{16}\sum_\alpha
\|B(E_\alpha\chi)\eta\|^2\right)^{1/2}
\le CN^{65/4}V_1[\eta]^{1/2}.
}
\tag{28}
$$

Fiber contraction gives $V_1[\eta]\le\int\delta_b^2B^{-1}\|u(b)\|_f^2db$. For the actual first-root states this is the established weighted physical curvature budget in [Block complement moment](block-complement-moment.md), finite without a radius moment of $\eta$.

There is also an arbitrary-test form estimate. For physical slow $\xi$, the weighted slow kinetic and potential estimate applied to $B^{-3/2}\xi$ gives

$$
\int\frac{\delta_b^2}{B^3}|\xi|^2
\le C\left[R^{-3}q_s[\xi]+(C_NR^{-2}+R^{-5})\|\xi\|^2\right],
\qquad C_N\le CN^{3/2}.
\tag{29}
$$

Together with (4), it controls the common fast column in the canonical slow graph norm. Define the complete normal column

$$
\mathfrak B_\alpha=(1-P)D_\alpha J.
\tag{30}
$$

Its other terms are the normal section derivative and the exact remainder column. Using (12)--(13), the Gaussian row-column argument from [Ordered line remainder row](block-line-row.md), and (29), one obtains the conservative uniform bound

$$
\boxed{
\left(\frac1{16}\sum_\alpha\|\mathfrak B_\alpha\xi\|^2\right)^{1/2}
\le C\left[
N^{65/4}R^{-3/2}q_s[\xi]^{1/2}
+N^{17}R^{-1}\|\xi\|\right].
}
\tag{31}
$$

This holds for slow tests supported where the common section is defined, initially on a compact slow core and then by form closure. It is a bound for the full fast Gaussian lift, not an assertion that it satisfies a hard fast Dirichlet condition. The fast term (26) is included in (31). At $\varepsilon\asymp N^{-1}$, $R\gg N^{35/2}$ makes this normal column small relative to $(q_s[\xi]+\varepsilon\|\xi\|^2)^{1/2}$.

## Actual transition and complement

For an actual physical tube vector $u$, put

$$
\eta=\sigma J^*u,\qquad
w=\sigma(1-P)u,\qquad
z=(1-\sigma P)u.
\tag{32}
$$

All expressions with the common line are extended by zero through the cutoff collar. Thus $\sigma u=J\eta+w$ is a globally defined decomposition on the root domain.

Let $M=\|u\|^2$, $Q_E=q_E[u]=\langle u,H_fu\rangle$, and

$$
\mathcal F=C_h\left[q_H[u]+
\left(\frac{N^{24}}{R^2}+\frac{N^{11/2}}R\right)M\right].
\tag{33}
$$

The accepted tube coercivity gives $Q_E+q_A[u]\le\mathcal F$ when $R\ge C_hN^{19/2}$. The excited fast spectrum is at least $\delta_0/16$, while on the cutoff transition the ground energy is at least $\delta_0/32$. Pointwise spectral decomposition consequently gives

$$
\boxed{
M-\|\eta\|^2\le\frac{CN^{9/2}}R Q_E,
\qquad
\int B\|z\|_f^2+\int_{\rm tr}B\|u\|_f^2
\le CN^{9/2}Q_E.
}
\tag{34}
$$

In particular, this controls the actual transition region, not only a formal cutoff coefficient. It also gives

$$
W_w:=\int B\|w\|_f^2\le CN^{9/2}\mathcal F,
\qquad
U_1:=\int_{\rm tr}B\|u\|_f^2\le CN^{9/2}\mathcal F.
\tag{35}
$$

No slow cutoff is inserted to derive these inequalities. The first discarded norm is explicitly at most

$$
C_h\left[
\frac{N^{9/2}}R q_H[u]
+\left(\frac{N^{57/2}}{R^3}+\frac{N^{10}}{R^2}\right)M
\right].
\tag{36}
$$

The line commutator uses the normal derivative in (12). The Clifford Gram estimate over $\ell$ slow directions, together with (15), gives

$$
q_s[w]^{1/2}\le q_s[u]^{1/2}
+CN^{29/4}R^{-1}\|u\|.
\tag{37}
$$

Here $q_s$ on a fast-valued kinematic section is the average of the sixteen canonical slow charge squares. On $|t|<h$, the bounded quadratic remainder and the tube coercivity give $q_s[u]\le C_h(\mathcal F+M)$. The slow Yukawa lower bound then gives finite unweighted complement budgets

$$
\boxed{
K_w+V_w:=
\|\nabla_bw\|^2+\int\delta_b^2\|w\|_f^2
\le C\bigl(q_s[w]+C_NW_w\bigr).
}
\tag{38}
$$

Scalar slow-radius truncation and form closure justify (38), exactly as in the accepted complement-moment argument. This is a derivative and internal-potential bound for $w$, not a claim that $q_s$ controls the unweighted gradient of an arbitrary retained coefficient.

The retained coefficient belongs to the ordinary physical slow form domain. On the smooth core, the product rule and (13), (15) give

$$
q_s[\eta]^{1/2}\le q_s[u]^{1/2}+CN^{14}R^{-1}\|u\|.
\tag{38a}
$$

The extraction preserves compact slow support, and its gauge equivariance makes the result slow physical. Core approximation therefore extends (38a) to the actual tube form domain. Equation (31), together with the bounded diagonal in (39), places $J\eta$ in the full-fast-slice charge form domain. The same is true of $w=\sigma u-J\eta$. This justifies the contracted equations below by form closure. Neither projected vector is assumed to keep the original hard fast support, and no unweighted slow derivative of $\eta$ or second derivative of the original cutoff is assumed.

## Common diagonal

The common section is even, and so are all its parameter derivatives. Hence both $J^*E_\alpha J$ and the entire diagonal compression of $\sum C_{\alpha\mu}p_{b_\mu}$ vanish. For every spinor direction,

$$
\mathfrak A_\alpha:=J^*D_\alpha J=D^s_\alpha+W_\alpha,
\qquad
W_\alpha=c_\alpha(A)+J^*(\mathcal B_{2,\alpha}+\mathcal C_{3,\alpha})J,
\quad A=-i\langle\chi,d\chi\rangle_f.
\tag{39}
$$

These are ordinary physical slow operators in the single shared phase (8). Uniformly, $\|W_\alpha\|\le CN^{14}/B$.

The stronger actual weighted diagonal bound also survives the change of line. To show it without a path staying inside the simple region, let $W^*_{\alpha}$ be (39) with the reference section $\chi_*$ in place of $\chi$. The commuting cancellation and derivative proof in [Ordered line remainder row](block-line-row.md) is uniform in the projected spinor $\alpha$, even when the reference section was selected using $v_*$. Thus

$$
\|W^*_{\alpha}\|\le CN^{45/2}\sqrt{\delta_b}/B^2.
\tag{40}
$$

Write $d=\|P-P_*\|$. The selected gap and (4) imply

$$
d\le4\sqrt{e_0/\Gamma}
\le CN^{37/2}\delta_b/B^2.
\tag{41}
$$

The phase (8) has positive real overlap with $\chi_*$. Direct differentiation of that normalization gives

$$
|A-A_*|\le Cd\bigl(\|dP\|+\|dP_*\|\bigr).
\tag{42}
$$

For example, in $\langle P\chi_*,dP\chi_*\rangle$ only the component $(1-P)\chi_*$ contributes, since $P(dP)P=0$; it has norm $d$. In the differentiated $\chi_*$ term, its phase contribution cancels $A_*$, leaving its normal derivative. The overlap lower bound in (7) controls the denominators. The static expectation difference is at most $Cd$ times the quadratic Gaussian moment plus the cubic multiplier norm. Consequently

$$
\|W_\alpha-W^*_{\alpha}\|
\le CN^{51/2}\delta_b/B^3.
\tag{43}
$$

Since $\delta_b\le CB^2$, (40)--(43) prove

$$
\boxed{
\|W_\alpha\|\le CN^{51/2}\frac{\sqrt{\delta_b}}{B^2},
\qquad
\|B^{7/4}W_\alpha\eta\|
\le CN^{51/2}V_1[\eta]^{1/4}\|\eta\|^{1/2}.
}
\tag{44}
$$

Thus either retaining the common diagonal or moving it to a canonical slow source is justified with the same moment discipline as before.

## Simultaneous physical equation

Use an actual physical charge multiplet, with right Clifford matrices $\Gamma_\alpha$ and $\Gamma_\alpha\Gamma_\beta+\Gamma_\beta\Gamma_\alpha=2\delta_{\alpha\beta}$. After the original localization, write its sixteen exact charge equations as

$$
D_\alpha u=\sqrt\varepsilon\,u\Gamma_\alpha+\kappa_\alpha.
\tag{45}
$$

All coefficients and budgets can be interpreted in the Hilbert direct sum over the finitely many multiplet components. The same extraction (10) is applied to every component. Multiplying (45) by $\sigma$ gives

$$
D_\alpha(\sigma u)
=\sqrt\varepsilon\,(\sigma u)\Gamma_\alpha
+\sigma\kappa_\alpha+[D_\alpha,\sigma]u.
\tag{46}
$$

The exact new cutoff commutator includes the missing-momentum symbol:

$$
[D_\alpha,\sigma]
=-i\left(c_\alpha(d\sigma)
+\sum_{\mu\perp e}C_{\alpha\mu}\partial_\mu\sigma\right).
\tag{47}
$$

Let $\xi_\mu=(1-P)\partial_\mu\chi$. Contracting (46) and using $\sigma u=J\eta+w$ gives, simultaneously for all sixteen directions,

$$
\boxed{
\mathfrak A_\alpha\eta
=\sqrt\varepsilon\,\eta\Gamma_\alpha+s_\alpha,
}
\tag{48}
$$

where the complete source is

$$
\begin{aligned}
s_\alpha={}&\sigma J^*\kappa_\alpha
+J^*[D_\alpha,\sigma]u
-\langle E_\alpha\chi,w\rangle_f\\
&-i\sum_\mu c_{\alpha\mu}\langle\xi_\mu,w\rangle_f
-J^*\mathcal R_\alpha w.
\end{aligned}
\tag{49}
$$

The sign of the connection row follows by differentiating $J^*w=0$. In particular no assertion $E_\alpha\chi=0$ was used. The new fast term is displayed explicitly.

All new intrinsic and transition sources in (49) have the required three-halves weight. For the fast feedback, (4), (26), and (38) give the exact estimate

$$
\boxed{
\left(\frac1{16}\sum_\alpha
\|B^{3/2}\langle E_\alpha\chi,w\rangle_f\|^2\right)^{1/2}
\le CN^{65/4}V_w^{1/2}.
}
\tag{50}
$$

The common Gaussian moments improve the static remainder row to $CN^5/B$ and its slow derivative coefficient to $CN^{9/2}/B^{3/2}$. The normal-line contraction costs at most $CN^{29/4}/B$. On the original fast tube the symbol in (47) has norm at most $C(1+\sqrt N h/g)|d\sigma|$, and the parenthesis is bounded at the exterior scale. Combining these estimates yields

$$
\boxed{
\begin{aligned}
\|B^{3/2}(s-\sigma J^*\kappa)\|_{\rm rms}
\le C_h\bigl[&N^{65/4}\sqrt{V_w}
+N^{29/4}\sqrt{W_w}\\
&+N^{9/2}\sqrt{K_w}
+N^{25/4}\sqrt{U_1}\bigr],
\end{aligned}
}
\tag{51}
$$

where $\|\cdot\|_{\rm rms}^2=16^{-1}\sum_\alpha\|\cdot\|^2$. No second cutoff derivative is required for this charge equation.

If $h_\alpha=s_\alpha-W_\alpha\eta$ denotes the source in the canonical slow equation, (44) adds at most

$$
CN^{51/2}R^{-1/4}V_1[\eta]^{1/4}\|\eta\|^{1/2}
\tag{52}
$$

to the right side of (51). Thus the common-band operation introduces no new obstruction to the three-halves weighted intrinsic source. The original geometric part of $\kappa$ still has only the previously proved first-power weight; (51) does not upgrade it.

## Charge compatibility and slow form

The same line in every equation gives an exact compatibility identity. On physical slow core tests $\xi,\eta$ supported in $U_{20}$,

$$
\begin{aligned}
&\langle\mathfrak A_\alpha\xi,\mathfrak A_\beta\eta\rangle
+\langle\mathfrak A_\beta\xi,\mathfrak A_\alpha\eta\rangle\\
&\quad+\langle\mathfrak B_\alpha\xi,\mathfrak B_\beta\eta\rangle
+\langle\mathfrak B_\beta\xi,\mathfrak B_\alpha\eta\rangle
=2\delta_{\alpha\beta}q_H[J\xi,J\eta].
\end{aligned}
\tag{53}
$$

This is the full physical charge anticommutator followed by the orthogonal decomposition $P+(1-P)$. In particular,

$$
q_H[J\xi]
=\frac1{16}\sum_\alpha
\left(\|\mathfrak A_\alpha\xi\|^2
+\|\mathfrak B_\alpha\xi\|^2\right).
\tag{54}
$$

The normal-column term includes (26); it cannot be dropped from the compressed Hamiltonian. Equation (31) makes the defect in (53) quantitatively small in the stated exterior graph regime, but it is not an exact supersymmetry algebra for the $\mathfrak A_\alpha$ alone.

Finally, the canonical physical slow identities $(D^s_\alpha)^2=H_s$ and the common multiplet equations imply, in the slow form dual,

$$
\boxed{
(H_s-\varepsilon)\eta
=\frac1{16}\sum_\alpha
\left(D^s_\alpha h_\alpha+\sqrt\varepsilon\,h_\alpha\Gamma_\alpha\right),
}
\tag{55}
$$

and

$$
\|(H_s+\varepsilon)^{-1/2}(H_s-\varepsilon)\eta\|
\le\sqrt2\,\|h\|_{\rm rms}.
\tag{56}
$$

All internal energies, including the spectral band arbitrarily close to $\varepsilon$, remain in $H_s$. The result supplies a differentiable common physical reduction, actual transition control, and simultaneous sourced equations. It does not divide by an internal threshold, infer a positive radius moment, remove the original localization source, or establish a physical point-spectrum atom.
