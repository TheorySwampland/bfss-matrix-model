# Algebra of the stopped angular form

The thirty-ninth-batch [actual transport theorem](stopped-angular-transport.md) supplies first-extraction Clifford control, scalar suffix transport and canonical synthesis of the grouped first-cut current. The fortieth-batch [later Clifford-current theorem](stopped-clifford-transport.md) makes its later-suffix current perturbative. The surviving first-cut stopped/free derivative split and cross-cut collision compatibility still prevent application of the local factorization below to the complete signed current.

## Result and scope

The sum over all sixteen canonical charges admits an exact local factorization that a single-charge Clifford calculation misses. A stopped first-order symbol of the form

$$
\frac1{16}\sum_\alpha\Gamma_\alpha^R c_\alpha(y)(v\cdot p_y)
$$

is a sum of commutators with the stopped charges, up to a cubic-fermion multiplier containing derivatives of its coefficients. The quadratic-fermion coefficients can be chosen so that every interacting potential contribution cancels exactly. Their construction has a finite-dimensional inverse bounded independently of the stopped color dimension. On a smooth region with bounded coefficient derivatives, this gives the desired mixed bound by stopped canonical energy, rather than a free-gradient bound for an interacting child.

This is not yet a factorization estimate for the actual angular current. Its original bare maps and suffixes have not been converted into multiplication by an output angular vector field. The directional derivative in the actual stopped-position form also has descendant-free components, whereas a commutator with a stopped charge can produce only stopped derivatives. Finally, the original spectral angular multipliers have collision Hessians; the cubic multiplier cannot be declared inverse-radius merely from homogeneity.

An exact scalar grouping identity for the original dyadic labels is recorded below. It removes redundant decorations on the diagonal of their two-point kernel. The off-diagonal kernel defect and the surviving first-cut current remain. No partition, fast map, or actual coefficient is replaced in this note.

This is a thirty-eighth-batch derivation. The entry was reread in full. The inputs are [the actual angular-domain theorem](stopped-angular-domain.md), [the angular Ward identity](stopped-angular-current.md), [the ordered root partition](root-partition.md), and the original scalar factors in [spectral tree localization](tree-localization.md). Only this new note is changed. The finite Clifford calculation below is a new algebraic construction, not an independent review of the existing forest theorem.

## Actual form retained

Use exactly the notation of the angular-domain theorem:

$$
w=\rho u,\qquad a_j=\chi_j,\qquad P_j=H_j\Gamma_j,
\qquad \eta_j=P_ja_jw.
\tag{1}
$$

Here $H_j$ is the actual later analysis, and $\Gamma_j$ is the actual gated fast extraction. The right Clifford action is denoted by $\Gamma_\alpha^R$, so that $\Gamma_\alpha^R\eta=\eta\Gamma_\alpha$; it commutes with every left physical operator. With a common physical radial truncation $w_A$, the already proved identity is

$$
\boxed{
\mathcal J_{{\rm ang},k}
=-\frac q{16\kappa}\sum_\alpha
\lim_{A\to\infty}\operatorname{Im}\sum_j
\left\langle P_j[H,a_j]w_A\Gamma_\alpha,
C^{\rm stop}_{\alpha,j}P_ja_jw_A\right\rangle
+\mathcal R_{k,N},
\qquad
|\mathcal R_{k,N}|\le\frac{qP_N}{R}M^2.
}
\tag{2}
$$

The limit in (2) is profile independent. Absolute integrability of the untruncated stopped-position pairing is not a premise. In particular, $P_j[H,a_j]w$ is not identified here with an output differential multiplier applied to $\eta_j$.

## Finite Clifford map

Fix a canonical stopped product. Let $d$ be the sum of its nonabelian color dimensions and put $W=\mathbb R^{16}\otimes\mathbb R^d$. Choose real symmetric Spin(9) matrices with $\{\gamma_i,\gamma_j\}=2\delta_{ij}$. Set

$$
T_i=\gamma_i,\qquad T_{ij}=\gamma_i\gamma_j\quad(i<j),
\qquad A\in\{i\}\cup\{ij:i<j\}.
\tag{3}
$$

For sixteen real skew matrices $F_\beta$ on $W$, define

$$
(LF)_{Aa,rb}
=\sum_{\beta,s}(T_A)_{\beta s}F_{\beta,sa,rb}.
\tag{4}
$$

The target carries its ordinary Euclidean norm. On each skew matrix use $\|F\|_{\rm sk}^2=\sum_{m<n}|F_{mn}|^2$. The adjoint is then

$$
(L^*D)_{\beta,sa,rb}
=\sum_A\left[(T_A)_{\beta s}D_{Aa,rb}
-(T_A)_{\beta r}D_{Ab,sa}\right].
\tag{5}
$$

Let $P$ interchange the two color slots, and let $\mathsf H$ act on the vector/two-form and spinor slots:

$$
(PD)_{Aa,rb}=D_{Ab,ra},\qquad
(\mathsf H D)_{Aa,rb}
=\sum_{B,t}(T_B^tT_A)_{rt}D_{Ba,tb}.
\tag{6}
$$

Direct substitution in (4)--(5), using $\operatorname{Tr}(T_A^tT_B)=16\delta_{AB}$, gives

$$
LL^*=16I-P\mathsf H.
\tag{7}
$$

Both $P$ and $\mathsf H$ are self-adjoint and they commute. The Clifford identity needed to invert (7) is

$$
\boxed{(\mathsf H-13I)(\mathsf H-4I)(\mathsf H+12I)=0.}
\tag{8}
$$

Here is a finite derivation of (8). Suppress the color indices and write a target as a vector-spinor $u_i$ and an antisymmetric two-form-spinor $w_{ij}$. Put

$$
t=\sum_i\gamma_i u_i,\qquad
z=\sum_{i<j}\gamma_i\gamma_jw_{ij},\qquad
q_i=\sum_j\gamma_jw_{ij},\qquad
(Ra)_{ij}=\gamma_i a_j-\gamma_j a_i.
$$

Anticommuting the spatial gamma matrices in (6) gives

$$
\mathsf H(u,w)
=\left(2u+2q-\gamma(t+z),
-2Ru+4w+2Rq+\gamma_2(t-z)\right),
\tag{9}
$$

where $(\gamma s)_i=\gamma_i s$ and $(\gamma_2s)_{ij}=\gamma_i\gamma_j s$. The gamma-traceless two-form sector $q=0$ has dimension $432$ and eigenvalue $4$. On $u$ gamma-traceless and $w=Ra$ with $a$ gamma-traceless, (9) reduces to

$$
\begin{pmatrix}2&-14\\-2&-10\end{pmatrix},
$$

with eigenvalues $4,-12$, each on a $128$-dimensional sector. On $u=\gamma s$, $w=\gamma_2r$, it reduces to

$$
\begin{pmatrix}-7&20\\5&8\end{pmatrix},
$$

with eigenvalues $13,-12$, each on a $16$-dimensional sector. These sectors have total dimension $720=45\cdot16$, proving (8). This calculation uses only the spatial Clifford relations.

With $P_\pm=(I\pm P)/2$, (7)--(8) give the explicit inverse

$$
\boxed{
(LL^*)^{-1}
=P_+\frac{\mathsf H^2+11\mathsf H+24I}{1008}
+P_-\frac{\mathsf H^2-21\mathsf H+184I}{2320},
\qquad LL^*\ge3I.
}
\tag{10}
$$

Consequently every target $D$ has the canonical solution

$$
F=L^*(LL^*)^{-1}D,\qquad
LF=D,\qquad
\sum_\beta\|F_\beta\|_{\rm sk}^2\le\tfrac13\|D\|^2.
\tag{11}
$$

All constructions commute with orthogonal changes of color basis. If both color slots of $D$ belong to the stopped product, the same is true of $F$. No fast fermion or choice of a basis inside a spectral eigenspace is introduced by this algebra.

## Exact potential cancellation

Normalize the stopped fermions by $\{\theta_m,\theta_n\}=2\delta_{mn}$. Write the stopped charges as

$$
S_\beta=\sum_I c_{\beta,I}p_I+V_\beta,
\qquad
c_{\beta,ia}=\sqrt\kappa\sum_s(\gamma_i)_{\beta s}\theta_{sa},
\qquad p_I=-i\partial_I.
\tag{12}
$$

Every $V_\beta$ is a linear combination of $(\gamma_i\gamma_j)_{\beta s}\theta_{sa}$ with scalar stopped-commutator coefficients. Their fixed normalization is immaterial to the cancellation below. Let $y$ be the stopped position and let $v$ be a real stopped vector field, possibly depending on spectator coordinates. For each $\alpha$, prescribe

$$
D^\alpha_{ia,rb}
=v_i^a\sum_j(\gamma_j)_{\alpha r}y_j^b,
\qquad D^\alpha_{ij,a,rb}=0,
\qquad
F^\alpha=L^*(LL^*)^{-1}D^\alpha.
\tag{13}
$$

For a skew matrix $F$, set

$$
J(F)=\frac14\sum_{m,n}F_{mn}\theta_m\theta_n,
\qquad
B_\beta=\frac1{16}\sum_\alpha\Gamma_\alpha^R J(F^\alpha_\beta).
\tag{14}
$$

The operators $B_\beta$ are even and skew-adjoint. The elementary CAR identity

$$
[\theta(r),J(F)]=\theta(r^tF)
\tag{15}
$$

and the zero two-form target in (13) prove

$$
\sum_\beta[V_\beta,B_\beta]=0.
\tag{16}
$$

This cancels every two-form potential coefficient, not merely a selected potential expectation. It does not remove any canonical interacting factor from the charge.

Define the self-adjoint principal coefficients and their symmetric differential expression by

$$
A_I=\frac1{16}\sum_\alpha\Gamma_\alpha^R c_\alpha(y)v_I,
\qquad
\mathcal O_v=\frac12\sum_I\{A_I,p_I\}.
\tag{17}
$$

Equations (11)--(16) give $\sum_\beta[c_{\beta,I},B_\beta]=A_I$. Expanding the derivative in the charge commutator therefore gives the exact local identity

$$
\boxed{
\mathcal O_v
=\sum_\beta[S_\beta,B_\beta]+\mathcal C_v,
\qquad
\mathcal C_v=\frac i2\sum_{\beta,I}
\{c_{\beta,I},\partial_I B_\beta\}.
}
\tag{18}
$$

The anticommutator in $\mathcal C_v$ is purely of fermion degree three. Symmetric quantization in (17) accounts exactly for the degree-one divergence term. Thus (18) retains the full coefficient-derivative remainder instead of hiding it in a symbolic equality. It holds first for smooth coefficients and compact physical chart cores. For gauge-equivariant $y,v$, color equivariance of the construction makes $B_\beta$ physical.

## Local stopped-energy estimate

The finite inverse and the elementary operator bound for a fermion bilinear give polynomial constants $C_N$ such that

$$
\left(\sum_\beta\|B_\beta\|^2\right)^{1/2}
\le C_N|y||v|,
\qquad
\|\mathcal C_v\|
\le C_N\left(|v|+|y||\nabla_yv|\right).
\tag{19}
$$

No optimized rank power is needed here. For a compact physical vector $\zeta$, let $E_{\rm stop}[\zeta]=16^{-1}\sum_\beta\|S_\beta\zeta\|^2$. Since $B_\beta^*=-B_\beta$, integration of the entire commutator gives

$$
\left|\sum_\beta\langle\zeta,[S_\beta,B_\beta]\zeta\rangle\right|
\le 8E_{\rm stop}[\zeta]^{1/2}
\left(\sum_\beta\|B_\beta\zeta\|^2\right)^{1/2}.
\tag{20}
$$

In particular, if $|y||v|\le A$ and $\|\mathcal C_v\|\le K/R$ on this region, then

$$
\boxed{
|q\langle\zeta,\mathcal O_v\zeta\rangle|
\le C_NAq\|\zeta\|E_{\rm stop}[\zeta]^{1/2}
+\frac{qK}{R}\|\zeta\|^2
\le\epsilon q^2\|\zeta\|^2
+C_NA^2\epsilon^{-1}E_{\rm stop}[\zeta]
+\frac{qK}{R}\|\zeta\|^2.
}
\tag{21}
$$

This estimate does not assign an eigenvalue to an individual stopped child. It also does not estimate its ordinary gradient by its interacting energy. The actual potential cancellation occurs before the charge form is estimated.

## Collision remainder

For the original scalar angular family, the proved second-derivative bound is

$$
\sum_j|D^2a_j|^2
\le C\left(\frac{N^{10}}{r^4}+\frac{N^4}{r^2}\Lambda\right),
\qquad
\Lambda=\sum_{e,a<b}|\lambda_b(X_e)-\lambda_a(X_e)|^{-2}.
\tag{22}
$$

If one formally puts $v=\nabla a_j$ in (19), its Hessian term is multiplied by $|y|$. The available comparison $|y|\le Cr$ would leave an unweighted inverse-gap term. The angular-domain theorem instead controls these Hessians with a negative total-radius weight, using the complete canonical charge and collision Hardy inequality. That estimate does not supply the inverse-radius multiplier premise of (21) after the extra factor $|y|$ has been inserted.

The cubic remainder in (18) must therefore be retained for the actual spectral family. Symmetric quantization alone removes only its degree-one part; no general cancellation of its symmetric-Hessian degree-three part is asserted. An alternative choice in the kernel of $L$, or a cancellation after the actual label sum, would be an additional construction.

## Original first-cut grouping

The original scalar labels have the form

$$
a_{e,\boldsymbol m}(x)
=\omega_e(x)\prod_{i=1}^{n-1}u_{m_i}(g_{e,i}(x)/s(x)),
\qquad s=r/(16n^{3/2}).
\tag{23}
$$

Group the unchanged labels by axis $e$ and first noncollision boundary $h$: $m_i=0$ for $i<h$, $m_h\ge1$, and all later $m_i$ remain unrestricted. The scalar identity $\sum_m u_m^2=1$ gives exactly

$$
\boxed{
p_{e,h}(x):=\sum_{\boldsymbol m:\,h\ {\rm first}}a_{e,\boldsymbol m}(x)^2
=\omega_e(x)^2
\prod_{i<h}u_0(g_{e,i}/s)^2
\left[1-u_0(g_{e,h}/s)^2\right].
}
\tag{24}
$$

The impossible all-collision branch on the axis support gives $\sum_{e,h}p_{e,h}=1$. On the smooth locus, and hence in the weak first-derivative sense,

$$
\sum_{\boldsymbol m:\,h\ {\rm first}}
da_{e,\boldsymbol m}(x)a_{e,\boldsymbol m}(x)
=\tfrac12dp_{e,h}(x).
\tag{25}
$$

Equation (25) eliminates the later decorations only on the diagonal of the scalar two-point kernel. For two physical configurations $x,x'$, the exact identity is

$$
\begin{aligned}
&\sum_{\boldsymbol m:\,h\ {\rm first}}
da_{e,\boldsymbol m}(x)a_{e,\boldsymbol m}(x')\\
&\quad=\tfrac12dp_{e,h}(x)
+\sum_{\boldsymbol m:\,h\ {\rm first}}
da_{e,\boldsymbol m}(x)
\left[a_{e,\boldsymbol m}(x')-a_{e,\boldsymbol m}(x)\right].
\end{aligned}
\tag{26}
$$

Its second term has the exact row bound

$$
\left|\text{second term in (26)}\right|
\le
\left(\sum_{\boldsymbol m}|da_{e,\boldsymbol m}(x)|^2\right)^{1/2}
\left(\sum_{\boldsymbol m}|a_{e,\boldsymbol m}(x')-a_{e,\boldsymbol m}(x)|^2\right)^{1/2}.
\tag{27}
$$

There is no count of dyadic labels in (27). If both points and a joining path have radius comparable to $r$, the original first-derivative budget bounds it by $CN^4|x-x'|/r^2$ along a path of comparable length. This conditional scalar estimate is not an estimate for the actual extraction kernel.

To insert (26) into (2), the relevant original fast maps and actual suffixes must first be identified across the grouped labels, and their two physical kernel arguments must be compared in a common gauge. Neither the diagonal identity (25) nor bounded total-radius loss by itself supplies that comparison. Even after such a comparison, the first-cut derivative $dp_{e,h}$ survives, with its actual cut-dependent stopped position and suffix. Summing $dp_{e,h}$ alone does not cancel those operators.

## Remaining actual step

There are three distinct requirements before (21) can improve (2): an actual transport formula for its coefficient and angular differential row; control or cancellation of the descendant-free directional derivative; and a bound for the cubic collision remainder or a construction that removes it. A bounded multiplication commutator with a stopped charge cannot produce a free derivative, because the charge's principal symbol has only stopped momenta. Dependence of its coefficients on free coordinates does not change that fact.

The exact finite Clifford inverse proves that the interacting potential is not an algebraic obstruction to factoring the stopped derivative component. The scalar grouping proves a cancellation of redundant labels on the kernel diagonal. Neither statement yet changes the signed actual current in (2) or its existing nonvanishing direct bound. The finite-mass positive-point-spectrum question remains unresolved.

## Forty-second-batch continuation

The [forty-second-batch actual principal reduction](stopped-free-principal-current.md) applies this coefficient factorization to the full marked position, including free colors. The resulting bounded multiplier transports through the original extraction maps and cancels on the original ancestor after copied-discard localization. A separate mixed identity handles the stopped-position/free-derivative term. This supplies the actual favorable angular bound, with its stopped-energy cost retained.
