# Quadratic primitive for the binary child threshold

## Result

The actual anisotropic dilation primitive has another spectral factor that was not used in [the first threshold transfer](binary-child-threshold-transfer.md). Let $H$ be the physical canonical child Hamiltonian, let $Q_\alpha^2=H$, and let $\Omega$ be an actual normalized common zero mode with the accepted fixed-rank moments below five. For a real symmetric spatial matrix $B$, define

$$
f_B(U)=\frac12\sum_a (U^a)^{\mathsf T}BU^a,
\qquad
A_B=\frac12\sum_{ij,a}B_{ij}(U_i^ap_j^a+p_j^aU_i^a).
\tag{1}
$$

The full kinetic operator gives the exact identity

$$
\boxed{
H(f_B\Omega)=-iA_B\Omega,
\qquad
f_B\Omega\in D(H^3).
}
\tag{2}
$$

Consequently, with $P_+=\mathbf1_{(0,\infty)}(H)$ and $v_B=P_+(f_B\Omega)$, the computed cubic child columns have the stronger factorizations

$$
\boxed{
A_B\Omega=iHv_B,\qquad
Q_\alpha A_B\Omega=iS_\alpha H^{3/2}v_B,\qquad
HA_B\Omega=iH^2v_B,
}
\tag{3}
$$

where $S_\alpha=\operatorname{sgn}(Q_\alpha)$ on $P_+$ is bounded and commutes with $H$. These are identities in the actual physical closed domains. They do not use a child spectral gap. The first identity also proves $P_0A_B\Omega=0$, including when the child zero eigenspace is not assumed one dimensional.

There are three consequences.

* The charge column has a finite inverse third spectral moment, and the Hamiltonian column has a finite inverse fourth spectral moment, with exact values $\|v_B\|^2$.
* A cubic center coefficient with every position moment below five produces, through either identified column, a full child response with every center position moment below eleven. The new strong channel asymptotic improves this to a finite eleventh moment for the charge response and thirteenth moment for the Hamiltonian response. The near-source part is included; the stronger kernels are not incorrectly treated as locally integrable operator kernels.
* For a Spin(9)-invariant child zero mode, the static Hamiltonian return has an explicit positive quadratic form on symmetric $B$. For the actual binary matrix $B(\omega)=\frac12(I+\omega\omega^{\mathsf T})$, its coefficient is $26\langle K_U\rangle/9$.

The response theorem concerns the identified cubic source and the full physical child Hamiltonian. It does not identify the complete BFSS Schur remainder with that source, prove a nonzero parent channel amplitude, or give a rank-uniform kinetic-energy bound. The positive point-spectrum question remains separate.

## Actual domain

Write $H=-\Delta_U/2+V_B(U)+Y(U)$ on the physical child space. Both multiplication terms commute with $f_B$. The formal commutator is therefore

$$
[H,f_B]
=-\sum_{ij,a}B_{ij}U_j^a\partial_{U_i^a}
 -\frac{d}{2}\operatorname{tr}B
=-iA_B,
\qquad d=n^2-1.
\tag{4}
$$

All $U$ coordinates in (1) are canonical child coordinates. A change of relative-center normalization does not enter this identity.

The fourth position moment gives $f_B\Omega\in L^2$. The weighted graph hierarchy in [the expanding-charge parametrix](binary-expanding-charge-parametrix.md) gives $A_B\Omega\in L^2$ and $A_B\Omega\in D(H^2)$. The same proof there applies to every fixed symmetric $B$: $[Q_\alpha,A_B]$ is a constant-Clifford linear combination of child momenta and scalar curvature components, and the required iterates use at most four such letters. No $A_B^2\Omega$ domain is asserted.

Equation (4) holds against the compact physical core, because $H\Omega=0$ distributionally. Since its right side is in $L^2$, the adjoint characterization of the self-adjoint physical $H$ puts $f_B\Omega$ in $D(H)$ and identifies its image. The image lies in $D(H^2)$, hence $f_B\Omega\in D(H^3)$. This proves (2) without a cutoff estimate for an unbounded product of two dilation generators.

The polynomial $f_B$ is gauge invariant, so this argument remains in the physical space. It retains every child rotation type and fermion component; only the optional simplification of the return coefficient below assumes a Spin(9)-invariant $\Omega$.

## Spectral suppression

For a vector $w$, write $\mu_w(E)=\|\mathbf1_E(H)w\|^2$. Equation (3) gives

$$
\begin{aligned}
d\mu_{A_B\Omega}(\lambda)&=\lambda^2\,d\mu_{v_B}(\lambda),\\
d\mu_{Q_\alpha A_B\Omega}(\lambda)&=\lambda^3\,d\mu_{v_B}(\lambda),\\
d\mu_{HA_B\Omega}(\lambda)&=\lambda^4\,d\mu_{v_B}(\lambda).
\end{aligned}
\tag{5}
$$

In particular,

$$
\boxed{
\begin{aligned}
\int_{(0,\infty)}\lambda^{-3}
 \,d\mu_{Q_\alpha A_B\Omega}(\lambda)&=\|v_B\|^2,\\
\int_{(0,\infty)}\lambda^{-4}
 \,d\mu_{HA_B\Omega}(\lambda)&=\|v_B\|^2,\\
\|\mathbf1_{(0,t]}(H)Q_\alpha A_B\Omega\|^2
 &\le t^3\|v_B\|^2,\\
\|\mathbf1_{(0,t]}(H)HA_B\Omega\|^2
 &\le t^4\|v_B\|^2.
\end{aligned}
}
\tag{6}
$$

The norm on the right satisfies $\|v_B\|\le\|B\|_{\rm op}\|\,|U|^2\Omega\|/2$. It is a fixed-rank moment constant, not a universal constant. Additional positive powers of $H$ in a domain statement control high child energy; they would not by themselves supply (6). The improvement here comes from the exact quadratic commutator (4).

For the binary coefficient in [the cubic calculation](binary-cubic-charge-factorization.md), $B(\omega)=\frac12(I+\omega\omega^{\mathsf T})$. The map $B\mapsto v_B$ has a fixed finite source span, of dimension at most $45$. Smooth angular dependence therefore causes no loss of a child threshold factor: each source is a finite sum with scalar center coefficients and fixed child vectors. No derivative of the parent coefficient is needed for this observation.

## Weighted response including the source region

Let $K_c=-\Delta_c/2$ on $\mathbb R^9$. The coordinate in this section is the canonical relative center. For $a\in\{3/2,2\}$ consider

$$
b=(H+K_c)^{-1}H^aF,
\qquad P_+F=F.
\tag{7}
$$

The bounded factor $S_\alpha$ in the charge source commutes with this construction and may be inserted throughout. Set

$$
\frac52<s\le 2a+\frac52,
\qquad
\beta=a+\frac54-\frac{s}{2}\ge0.
\tag{8}
$$

The exact nine-dimensional resolvent kernel from the first threshold note is $G_\lambda(c)=c_9|c|^{-7}\Phi(|c|\sqrt{2\lambda})$. Its spectral scaling identity gives

$$
\int_{\mathbb R^9}|c|^{2s}
 \|G_H(c)H^av\|^2\,dc
=C_s\|H^\beta P_+v\|^2.
\tag{9}
$$

The condition $s>5/2$ is precisely local integrability of the scalar squared kernel with this weight. The exponential large-argument decay of $\Phi$ gives integrability at infinity. Tonelli and the substitution $t=|c|\sqrt{2\lambda}$ give (9), initially on bounded positive spectral intervals and then by closure.

Suppose $F$ is supported in $|c|\le L$, $L\ge1$. For $|c|>2L$, Minkowski, (9), and the source volume give

$$
\||c|^s b\|_{|c|>2L}
\le C_s\|H^\beta F\|_{L^1_c}
\le C_sL^{9/2}\|H^\beta F\|_{L^2_c}.
\tag{10}
$$

For the source region one instead uses joint spectral calculus:

$$
\|b\|_{L^2_c}\le\|H^{a-1}F\|_{L^2_c},
\qquad
\frac{\lambda^a}{\lambda+|\xi|^2/2}\le\lambda^{a-1}.
\tag{11}
$$

Combining the two regions proves

$$
\boxed{
\|\langle c\rangle^s(H+K_c)^{-1}H^aF\|
\le C_s\left(
 L^{9/2}\|H^\beta F\|
 +L^s\|H^{a-1}F\|
\right).
}
\tag{12}
$$

This is not an application of Young's inequality to an operator kernel of order $|c|^{-10}$ or $|c|^{-11}$. Those kernels are not locally integrable in nine dimensions. The second term in (12), and its child graph norm, are essential.

At the gap-free far endpoints, $s=11/2$ for $a=3/2$ and $s=13/2$ for $a=2$, one has $\beta=0$. The near-source graph norm still requires $H^{1/2}F$ or $HF$, respectively. Equation (2) supplies these norms for the actual quadratic source vectors.

Apply (12) separately to dyadic pieces $F_R$. A useful noncompact-source statement is

$$
\boxed{
\|\langle c\rangle^sb\|
\le C_s\sum_{R\ge1}
 \left(R^{9/2}\|H^\beta F_R\|
       +R^s\|H^{a-1}F_R\|\right).
}
\tag{13}
$$

The unit ball is included as $R=1$. The estimate proves convergence of the actual response in weighted $L^2$ and solves (7) distributionally. The global $L^2$ solution is unique because $\ker(H+K_c)=0$. This uniqueness does not remove an inner-boundary source from an exterior BFSS channel problem.

## Cubic source with actual parent moment

Let

$$
F(c)=\sum_{j=1}^{J}\gamma_j(c)a_j(c)v_j,
\quad J<\infty,\quad
|\gamma_j(c)|\le C\langle c\rangle^{-3},\quad
\sum_RR^p\|a_{j,R}\|^2<\infty,
\tag{14}
$$

where the fixed $v_j$ are quadratic primitives from (3). Their $H^\beta$ and $H^{a-1}$ norms in (13) are finite by (2). The source budget is bounded by a fixed child constant times

$$
\sum_R\bigl(R^{3/2}+R^{s-3}\bigr)\|a_{j,R}\|.
\tag{15}
$$

Dyadic Cauchy–Schwarz makes (15) finite whenever

$$
\boxed{p>3,\qquad 2s<p+6.}
\tag{16}
$$

The actual coefficient of [the intrinsic channel](binary-intrinsic-channel-gluing.md) obeys $\|a\|_{L^2(\mathcal A_R)}\le C\sqrt{M_R}$. The accepted actual parent moments therefore give the premise of (14) for every $p<5$. For either actual cubic column, (8) and (16) yield

$$
\boxed{
\int\langle c\rangle^q|b(c)|^2\,dc<\infty
\qquad\text{for every }q<11.
}
\tag{17}
$$

The response retains the full physical child Hilbert space and relative Clifford module. Angular factors in $B(\omega)$ are resolved into the finite source span noted after (6). The distinction between the two kernels remains useful: an additional input moment $p>5$ permits the charge endpoint $q=11$, while $p>7$ permits the Hamiltonian endpoint $q=13$. The argument through (17) uses only the actual parent moment range below five.

Equation (17) is stronger than the earlier seventh/ninth response moments for the same identified columns. It is still a response to the displayed cubic source, not a weighted estimate for every term of the complete parent Schur equation or for the whole parent state.

The new [one-derivative interface](binary-low-test-regularity.md) and [strong channel reconstruction](binary-weak-channel-asymptotic.md) supply precisely the additional input for both endpoints: the same actual selected coefficient $a$ has every exterior center moment below nine. Choose $7<p<9$ in (14). For the identified cubic charge and Hamiltonian sources, respectively, (13) then gives

$$
\boxed{
\|\langle c\rangle^{11/2}b_{\rm charge}\|
+\|\langle c\rangle^{13/2}b_{\rm Hamiltonian}\|<\infty.
}
\tag{17a}
$$

The stronger input is a moment of the selected coefficient proved by its strong asymptotic. It is not an improved moment assumption on the complete parent state. An exterior source may be completed inside a fixed ball for (17a); this does not dispose of the independent inner-boundary functional in the actual parent reduction.

## Exact static return coefficient

There is a quantitative nonvanishing statement for the child source itself. Write $\mathcal K=\langle\Omega,K_U\Omega\rangle$. Suppose for this section that $\Omega$ is Spin(9) invariant. Then

$$
\boxed{
\operatorname{Re}\langle Q_\alpha A_B\Omega,
 Q_\alpha A_C\Omega\rangle
=\frac{\mathcal K}{18}
\left(9\operatorname{tr}(BC)
       +\operatorname{tr}B\operatorname{tr}C\right).
}
\tag{18}
$$

Here $B,C$ are real symmetric matrices. This formula is independent of the selected charge. To derive it, diagonalize $B$ by a spatial rotation and consider

$$
E_B(t)=\langle\Omega,e^{itA_B}He^{-itA_B}\Omega\rangle.
\tag{19}
$$

The explicit coordinate dilation shows that $E_B$ is a finite sum of scalar exponentials multiplying the separate kinetic, quartic and Yukawa expectations. For isotropic dilation, $E_I(0)=E_I'(0)=0$ gives

$$
\langle V_B\rangle=\mathcal K,
\qquad
\langle Y\rangle=-2\mathcal K.
\tag{20}
$$

Rotational invariance distributes these expectations equally over the nine kinetic directions, thirty-six curvature pairs, and nine Yukawa directions. If $b_i$ are the eigenvalues of $B$, differentiation of (19) therefore gives

$$
\begin{aligned}
E_B''(0)
&=\frac{4\mathcal K+\langle Y\rangle}{9}\sum_i b_i^2
 +\frac{4\langle V_B\rangle}{36}
       \sum_{i<j}(b_i+b_j)^2\\
&=\frac{\mathcal K}{9}
 \left(9\operatorname{tr}B^2+(\operatorname{tr}B)^2\right),
\end{aligned}
\tag{21}
$$

using $\sum_{i<j}(b_i+b_j)^2=7\sum_i b_i^2+(\sum_i b_i)^2$. Form differentiation gives $E_B''(0)=2\|Q_\alpha A_B\Omega\|^2$. It is legitimate directly from the explicit conjugated charge and the existing first-word norms; no $A_B^2\Omega$ assumption is needed. Real polarization proves (18).

The same identity is an exact third spectral-moment sum rule for the quadratic position probe:

$$
\int_{(0,\infty)}\lambda^3\,d\mu_{f_B\Omega}(\lambda)
=\frac{\mathcal K}{18}
 \left(9\operatorname{tr}B^2+(\operatorname{tr}B)^2\right).
\tag{21a}
$$

For traceless $B$, the right side is $\mathcal K\operatorname{tr}(B^2)/2$. This concerns the full spectral measure, including the continuous part, and therefore does not assert a positive point-spectrum transition.

For the Hamiltonian source $w_B=HA_B\Omega$, spectral calculus now yields

$$
\begin{aligned}
\lim_{t\downarrow0}\langle w_B,(H+t)^{-1}w_B\rangle
 &=\|Q_\alpha A_B\Omega\|^2,\\
\|Q_\alpha A(\omega)\Omega\|^2
 &=\frac{26}{9}\mathcal K.
\end{aligned}
\tag{22}
$$

Since a nonzero $L^2$ state cannot have zero gradient, $\mathcal K>0$. Thus $B\mapsto HA_B\Omega$ is injective on the $45$-dimensional real space of symmetric $B$, with the exact static Gram form (18). This is injectivity of a child source map; it does not imply injectivity or nonvanishing of the parent boundary-amplitude map.

For example, let $(Ca)(c)=\gamma(c)A(\omega)\Omega\otimes a(c)$. The complete center-dependent return form satisfies

$$
0\le C^*H(H+K_c)^{-1}HC\le C^*HC,
\qquad
\langle a,C^*HC a\rangle
=\frac{26}{9}\mathcal K
 \int|\gamma(c)|^2|a(c)|^2\,dc.
\tag{23}
$$

The middle operator is defined by its positive form. The center dependence has not been commuted through its resolvent. For $\gamma=r^{-3}$, this identifies the coefficient of the $r^{-6}$ form bound in terms of the actual child kinetic energy, instead of an unspecified dilation moment.

This positive return is not an uncanceled physical scalar attraction. The isolated child family $e^{itA_B}He^{-itA_B}$ is exactly unitarily equivalent to $H$. Its second-order diagonal term and second-order virtual return cancel in its zero eigenvalue. Formula (22) calculates the return coefficient; it does not remove the companion diagonal term or identify an effective bound state.

The first and third moments also give a more explicit bound for the dilation primitive itself. The exact real-multiplier identity and Spin(9) invariance give

$$
\int\lambda\,d\mu_{f_B\Omega}(\lambda)
=\frac12\|(BU)\Omega\|^2
=\frac{\operatorname{tr}B^2}{18}\langle|U|^2\rangle.
\tag{23a}
$$

Cauchy–Schwarz in the same spectral measure, together with (21a), yields

$$
\boxed{
\|A_B\Omega\|^2
\le\frac1{18}
\left[\langle|U|^2\rangle\,\mathcal K\,
\operatorname{tr}B^2
\left(9\operatorname{tr}B^2+(\operatorname{tr}B)^2\right)\right]^{1/2}.
}
\tag{23b}
$$

For the binary $B(\omega)$ this becomes $\|A(\omega)\Omega\|^2\le\sqrt{13\langle|U|^2\rangle\mathcal K/27}$. Unlike the earlier elementary coordinate bound, it contains no explicit additive factor $n^2-1$. It still requires quantitative second-moment and kinetic-energy control to become a rank estimate. It bounds the near-source $HF$ norm in (12) using concrete child observables.

## Remaining rank quantity

The new source suppression and weighted response are gap free. The constants involving $v_B$ still depend on the child's fourth position moment and positive graph norms. Equation (22) improves the static return constant to the concrete quantity $\mathcal K_n$, but no upper bound with the needed rank scaling has been proved here. In particular, positivity of $\mathcal K_n$ is not a uniform lower bound on a parent channel amplitude.

There is an explicit shrinking-window criterion. For the binary $B(\omega)$, whose operator norm is one, (6) gives at child rank $n$

$$
\boxed{
\|\mathbf1_{(0,\Lambda/n]}(H_n)H_nA(\omega)\Omega_n\|^2
\le\frac{\Lambda^4}{4n^4}
 \langle\Omega_n,|U|^4\Omega_n\rangle.
}
\tag{24}
$$

Thus a separately established fourth-moment bound $o(n^4)$ would make this actual cubic Hamiltonian column lose its total spectral weight in every fixed $1/n$ window. A natural-radius estimate of order $\langle|U|^4\rangle=O(n^{10/3})$ would give $O(n^{-2/3})$ in (24), but that estimate is not supplied here. Conversely, a positive lower bound on the left side forces fourth-moment growth of order at least $n^4$. This controls a specified child transition column, including its continuous spectral weight; it is not exclusion of eigenvalues or a statement about the parent point spectrum.

The complete parent reduction also contains its actual inner-boundary source, higher coefficient remainder, and other child sectors. Their membership in the source class (14) has not been established by (2). A strong weighted closure or a quantitative observation theorem for those terms remains necessary before using this calculation to infer nonvanishing or natural-radius capture.

## Provenance

The unit entry was reread in full for this continuation. The forum is closed and no partner or other research unit is used. The Markdown style skill remains in use. The new quadratic commutator, source transfer and static tensor coefficient are direct calculations from the actual child operator and the accepted graph hierarchy. The local links, display delimiters, equation tags, control characters and whitespace were checked; the $26/9$ coefficient and its pair-sum identity were checked with exact rational arithmetic through `uv`. No external source, shared metadata edit, historical note edit or commit is part of this note. The derivation is pending independent review.
