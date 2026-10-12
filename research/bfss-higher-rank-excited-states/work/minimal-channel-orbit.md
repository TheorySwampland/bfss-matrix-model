# Minimal channel orbit

Date: 2026-10-12. Status: exact representation derivation, not independently reviewed. The result determines every scalar orbital degree in a Spin(9) channel, including its multiplicity and antipodal sign. It supplies a centrifugal obstruction for every asymptotically optimal channel, including the three-row rectangle. It does not determine the full interacting exterior correction or establish binding or eigenvalue absence.

## Exact statement

Write dominant Spin(9) weights in orthonormal coordinates as $\kappa_1\ge\kappa_2\ge\kappa_3\ge\kappa_4\ge0$ and similarly for $\mu$. Each weight is either integral in all coordinates or half-integral in all coordinates. Let

\[
 m_\ell(\kappa,\mu)
 =\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
   (V_\kappa,V_\mu\otimes\mathcal H_\ell(\mathbb R^9)).
\]

If $\kappa$ and $\mu$ have different central characters, then every $m_\ell$ vanishes. Suppose they have the same central character, and define

\[
 u_i=\min(\kappa_i,\mu_i),\qquad
 v_i=\max(\kappa_i,\mu_i),\qquad
 D=\sum_{i=1}^4|\kappa_i-\mu_i|,
\]

\[
 d_i=u_i-v_{i+1}\quad(1\le i\le3),\qquad m=u_4.
\]

Here $D,d_1,d_2,d_3,2m$ are integers. If any $d_i<0$, every $m_\ell$ vanishes. Otherwise the full generating polynomial is

\[
 \boxed{
 \sum_{\ell\ge0}m_\ell(\kappa,\mu)t^\ell
 =t^D\prod_{i=1}^3
   (1+t^2+\cdots+t^{2d_i})
   (1+t+\cdots+t^{2m}).}
 \tag{1}
\]

Consequently, a channel exists precisely when the central characters agree and $u_i\ge v_{i+1}$ for $i=1,2,3$. Its least and greatest orbital degrees are

\[
 \boxed{\ell_{\min}=D,\qquad
 \ell_{\max}=\kappa_1+\mu_1
       -\sum_{i=2}^4|\kappa_i-\mu_i|.}
 \tag{2}
\]

If $m=0$, exactly the degrees $D,D+2,\ldots,\ell_{\max}$ occur. If $m>0$, every integer from $D$ to $\ell_{\max}$ occurs. Both endpoint multiplicities are one.

The integral specialization is equivalent to the odd-orthogonal Pieri rule in [S. Okada, *Pieri Rules for Classical Groups and Equinumeration between Generalized Oscillating Tableaux and Semistandard Tableaux*, Corollary 3.4(1)](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i4p43/pdf/). The proof below derives (1) directly and includes spinorial weights without an extra rule.

## Character proof

The proof works for $B_n=\operatorname{Spin}(2n+1)$, with the evident replacements of $4$ by $n$. Let

\[
 \rho_i=n-i+\tfrac12,\qquad
 a_i=\kappa_i+\rho_i,\qquad b_i=\mu_i+\rho_i.
\]

Both $a$ and $b$ are strictly decreasing positive sequences. For torus coordinates $x_1,\ldots,x_n$, scalar harmonic characters satisfy

\[
 G(t,x):=\sum_{\ell\ge0}\chi_{\mathcal H_\ell}(x)t^\ell
 =(1+t)\prod_{j=1}^n
       \frac1{(1-tx_j)(1-tx_j^{-1})}.
 \tag{3}
\]

Indeed, the vector weights are $0,\pm e_1,\ldots,\pm e_n$, and removing the trace multiplies the symmetric-algebra series by $1-t^2$. For an integral vector $z$,

\[
 [x^z]G(t,x)
 =\frac{1+t}{(1-t^2)^n}t^{\sum_i|z_i|}.
 \tag{4}
\]

Multiply $\chi_\mu G$ by the Weyl denominator. The coefficient of the strictly dominant monomial $x^{\kappa+\rho}$ is the multiplicity series, because that monomial occurs with coefficient one only in its own Weyl alternant. Signed-permutation antisymmetrization and (4) therefore give

\[
 \sum_{\ell\ge0}m_\ell t^\ell
 =\frac{1+t}{(1-t^2)^n}
   \det_{1\le i,j\le n}
   \left(t^{|a_i-b_j|}-t^{a_i+b_j}\right).
 \tag{5}
\]

This calculation applies to both common weight lattices. Different central characters give half-integral exponent differences in (4), whose coefficients are zero.

For completeness the determinant in (5) has an elementary factorization. Fix $0<t<1$ and put

\[
 x_i=t^{-2a_i}-1,\qquad y_i=t^{-2b_i}-1.
\]

These are positive decreasing sequences, and

\[
 t^{|a_i-b_j|}-t^{a_i+b_j}
 =t^{a_i+b_j}\min(x_i,y_j).
 \tag{6}
\]

For positive decreasing $x,y$, the continuous Cauchy–Binet formula applied to

\[
 \min(x_i,y_j)
 =\int_0^\infty
   \mathbf1_{s<x_i}\mathbf1_{s<y_j}\,ds
\]

gives

\[
 \det(\min(x_i,y_j))
 =\min(x_n,y_n)
   \prod_{i=1}^{n-1}
   \bigl[\min(x_i,y_i)-\max(x_{i+1},y_{i+1})\bigr]_+.
 \tag{7}
\]

To see the integration domain explicitly, order the integration variables as $s_1>\cdots>s_n>0$. Each indicator determinant is one precisely when $x_i>s_i>x_{i+1}$, or respectively $y_i>s_i>y_{i+1}$, with bottom endpoints zero. Their common domain is the product of the intervals in (7); the interval order already enforces the order of the $s_i$.

Let $U_i=\min(a_i,b_i)$ and $L_i=\max(a_{i+1},b_{i+1})$. A nonzero determinant requires $U_i>L_i$, which is exactly $d_i\ge0$ since $U_i-L_i=d_i+1$ and $d_i$ is integral. In that case (6)–(7) yield

\[
 \det\left(t^{|a_i-b_j|}-t^{a_i+b_j}\right)
 =t^D(1-t^{2m+1})
       \prod_{i=1}^{n-1}(1-t^{2(d_i+1)}).
 \tag{8}
\]

Substitution in (5) and $\frac{1+t}{1-t^2}=\frac1{1-t}$ prove (1). As these identities hold for $0<t<1$, they also hold as formal series. The upper endpoint simplifies using

\[
 D+2\sum_{i=1}^{n-1}d_i+2m
 =\kappa_1+\mu_1-\sum_{i=2}^n|\kappa_i-\mu_i|,
\]

which proves (2). The asserted support follows because the first factors realize every even increment between zero and their maximum; the last factor either equals one or supplies every increment from zero through an integer at least one.

## Conjugation and dropped row

In the established exact superspin channel trivialization, physical internal SU(2) color conjugation is trivial and the relative action is the antipodal map. Thus the prescribed canonical sign is $\chi=(-1)^\ell$, with the fast-line sign fixed as in the [parity construction](superspin-parity-seed.md).

For a fixed feasible pair $(\kappa,\mu)$, formula (1) gives the exact sign criterion:

* If $m=0$, only $\chi=(-1)^D$ occurs. Since both weights are then integral, this equals $(-1)^{|\kappa|+|\mu|}$.
* If $m>0$, both signs occur. The least degree of a prescribed sign is $D$ if its parity agrees with $D$, and $D+1$ otherwise.

For integral $\kappa$, the exactly dropped weight

\[
 \delta\kappa=(\kappa_2,\kappa_3,\kappa_4,0)
\]

has $d_i=m=0$ and $D=\kappa_1$. Thus its multiplicity polynomial is exactly $t^{\kappa_1}$: there is a unique orbital degree and a single occurrence. The opposite sign requires a different internal type. Purely at the representation level, replacing the first coordinate of $\delta\kappa$ by $\kappa_2+1$ flips the admitted parity while preserving feasibility and changing the weight by one. This observation alone does not assert that this particular internal type belongs to the physical SU(2) Hilbert space; the [existing fermion seed construction](superspin-parity-seed.md) supplies physical choices with bounded shifts for both signs.

For half-integral $\kappa$, the valid minimal last-coordinate analogue is

\[
 \mu_*=(\kappa_2,\kappa_3,\kappa_4,\tfrac12).
\]

It has multiplicity polynomial

\[
 t^{\kappa_1-1/2}(1+t).
 \tag{9}
\]

Hence its two orbital degrees are $\kappa_1-\tfrac12$ and $\kappa_1+\tfrac12$, one for each sign. A dropped last coordinate zero would not be a valid half-integral Spin(9) weight.

## Uniform orbital concentration

The exact interval gives more than a formula for its minimum. For every admitted orbital degree, set

\[
 \varepsilon(\kappa,\mu)
 =\|\mu-\delta\kappa\|_1.
\]

The reference $\delta\kappa$ is used here as a real vector even in the half-integral case. The triangle inequality and the two endpoint formulas give

\[
 \boxed{|\ell-\kappa_1|
       \le\varepsilon(\kappa,\mu).}
 \tag{10}
\]

Indeed, both $D$ and $\ell_{\max}$ differ from $\kappa_1$ by at most this norm, because their values at $\mu=\delta\kappa$ are exactly $\kappa_1$ and each expression is 1-Lipschitz in $\mu$ for the $\ell^1$ norm.

Suppose $\kappa^{(k)}/k\to\Lambda$ and $\mu^{(k)}/k\to(\Lambda_2,\Lambda_3,\Lambda_4,0)$. Then, uniformly over every admitted degree and either admitted sign,

\[
 \frac{\ell}{k}\longrightarrow\Lambda_1,
 \qquad
 \frac{\ell(\ell+7)}{k^2}\longrightarrow\Lambda_1^2.
 \tag{11}
\]

In particular $\mu^{(k)}=\delta\kappa^{(k)}+O(1)$ gives $\ell=\kappa_1^{(k)}+O(1)$. This applies directly to the physical bounded-shift channel choices that attain the sharp leading threshold coefficient. Combined with any separate energy-rigidity result forcing all asymptotically optimal internal weights to approach the dropped rows, it applies to all such optimal channels. No energy-rigidity premise is needed for the representation estimate (10) itself.

For the three-row rectangle $\kappa=(k,k,k,0)$, feasibility forces

\[
 \mu_1\ge k,\qquad \mu_2=k,\qquad
 0\le\mu_4\le\mu_3\le k.
\]

The lower endpoint becomes

\[
 \ell_{\min}=\mu_1-\mu_3+\mu_4,
\]

and the upper endpoint is $\ell_{\max}=\mu_1+\mu_3-\mu_4$. Thus near-optimal $\mu/k\to(1,1,0,0)$ forces every $\ell/k\to1$ even though the fourth row of $\kappa$ is zero. Moreover, any admitted $\ell\le sk$ with $s<1$ obeys

\[
 \mu_3\ge\mu_1+\mu_4-sk\ge(1-s)k.
 \tag{12}
\]

This is an exact internal third-row cost for a low-orbital rectangle channel. Translating it to an energy penalty uses the already established internal semiclassical lower bound and the monotonicity of $F$.

For a canonically normalized free center kinetic energy $-\tfrac12\Delta_y$, the angular term is $\ell(\ell+7)/(2|y|^2)$. Equation (11) fixes its leading coefficient at $\Lambda_1^2 k^2/(2|y|^2)$ on asymptotically optimal channels. Controlling the interacting channel remainder at that order remains a separate analytic problem.
