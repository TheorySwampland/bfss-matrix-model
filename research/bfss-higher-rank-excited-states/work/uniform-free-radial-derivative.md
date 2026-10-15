# Uniform free radial derivative

Date: 2026-10-16. Batch: 047. Status: a proved free derivative bound uniform in every centrifugal channel and every retained threshold, with explicit polynomial dependence on the energy window in the form topology. The unit [entry](../ENTRY.md) was read in full. The accepted fixed-channel result is used only for pointwise existence at the opening; no fixed-channel constant is summed over angular momentum. No independent review is claimed.

## Result

Let $R\ge1$ and

$$
H_\nu=-\frac12\partial_r^2+\frac{\nu^2-1/4}{2r^2},
\qquad r>R,\qquad u(R)=0,\qquad
\nu=\ell+\frac72,\quad\ell=0,1,\ldots.
\tag{1}
$$

Write $\mathcal R_{\nu,a}(z)=(H_\nu+a-z)^{-1}$ with its outgoing physical boundary values. The lower physical side is obtained by conjugation. For $q>2$, put

$$
b_0(q)=\frac{2}{\sqrt{(2q-1)(2q-2)}},\qquad
b_1(q,n)=\frac{4}{\sqrt{n(n+1)/2}\sqrt{(2q-3)(2q-4)}},
\qquad b_1(q)=b_1(q,3).
\tag{2}
$$

Then, for every $\nu\ge7/2$ in (1), every real $a$, and every $\operatorname{Im}z\ge0$,

$$
\boxed{
\|\partial_z\mathcal R_{\nu,a}(z)\|_{L^2_q\to L^2_{-q}}
\le b_1(q,n)R^{4-2q}\le b_1(q)R^{4-2q},
\qquad n=\nu-\frac12.
}
\tag{3}
$$

There is no energy factor or minimum channel gap in this $L^2$ estimate. It also retains the explicit $O(n^{-1})$ angular improvement. The form estimate below is uniform in $n$; its additional massive-inverse terms are not claimed to have that same angular improvement.

For the form version, use the natural radial and angular form norm

$$
\|u\|_{\mathcal V_{\nu,a}}^2
=(1+a)\|u\|_2^2+\|u'\|_2^2
+(\nu^2-1/4)\|r^{-1}u\|_2^2,
\qquad a\ge0,
\tag{4}
$$

and define $X_{q,\nu,a}$ by $r^qu\in\mathcal V_{\nu,a}$ with zero Dirichlet trace, and $Y_{q,\nu,a}=(X_{-q,\nu,a})^*$. The positive $a\|u\|^2$ term may also be omitted everywhere; the same proof and bound hold. The radial half-density transformation identifies the angular kinetic part with the ordinary exterior kinetic form, so this norm is appropriate to an unrestricted angular direct sum. The natural form bound also implies the same bound on the original plain radial $H^1/H^{-1}$ spaces, by the continuous inclusions $X_{\rm natural}\hookrightarrow X_{\rm radial}$ and $Y_{\rm radial}\hookrightarrow Y_{\rm natural}$.

For any $a\ge0$, $0\le\operatorname{Re}z\le E$, and $0\le\operatorname{Im}z\le1$, set

$$
M_q(E)=E+2+\frac{q^2}{2},\qquad
\mathfrak C_q(E)=4\left[1+2M_q(E)b_0(q)+M_q(E)^2b_1(q)\right].
\tag{5}
$$

The explicit form bound is

$$
\boxed{
\|\partial_z\mathcal R_{\nu,a}(z)\|_{Y_{q,\nu,a}\to X_{-q,\nu,a}}
\le \mathfrak C_q(E)R^{4-2q}.
}
\tag{6}
$$

Thus the dependence on $E$ is at most quadratic. Every direct sum of these channels obeys the same bound, including arbitrary multiplicity and thresholds arbitrarily close to the energy under consideration. A direct-sum operator norm is the supremum of the component norms, so no channel-count factor appears.

The derivative has a uniform operator-norm Hölder modulus for every

$$
0<\alpha<\min\{1,q-2\}.
\tag{7}
$$

In particular, on each physical side and uniformly over the entire direct sum,

$$
\boxed{
\|\mathcal R(E_0+i\eta)-\mathcal R^+(E_0)\|_{Y_q\to X_{-q}}
\le\mathfrak C_q(E)R^{4-2q}\eta,
\quad 0\le E_0\le E,\quad0\le\eta\le1.
}
\tag{8}
$$

## Positive outgoing modulus

Put $n=\nu-1/2=\ell+3\ge3$ and use the phase-normalized outgoing Riccati–Hankel function

$$
u_n(x)=i^{n+1}\sqrt{\frac{\pi x}{2}}H^{(1)}_{n+1/2}(x),
\qquad u_n(x)\sim e^{ix}.
\tag{9}
$$

For real $x>0$, its squared modulus is the positive polynomial

$$
P_n(x)=|u_n(x)|^2
=\sum_{j=0}^n c_{n,j}x^{-2j},\qquad
c_{n,j}=\frac{(2j)!}{4^j(j!)^2}\frac{(n+j)!}{(n-j)!}.
\tag{10}
$$

This is [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#E17) after multiplication by $x^2$. In particular $P_n$ is decreasing. Define

$$
B_n=\frac{n(n+1)}2.
$$

Comparison of the coefficients gives the uniform adjacent-order inequality

$$
\boxed{P_n(x)\ge B_nx^{-2}P_{n-1}(x).}
\tag{11}
$$

Indeed, for $0\le j\le n-1$,

$$
\frac{c_{n,j+1}}{c_{n-1,j}}
=\frac{2j+1}{2(j+1)}(n+j)(n+j+1)
\ge\frac{n(n+1)}2.
\tag{12}
$$

This coefficient comparison uses the factorial formula exactly; it does not estimate the individual factorial coefficients by an order-dependent constant.

The derivative recurrence, obtained from [DLMF 10.51.2](https://dlmf.nist.gov/10.51#E2), is

$$
u_n'(x)+\frac n x u_n(x)=i u_{n-1}(x).
\tag{13}
$$

For real $k>0$ and $v\ge s>0$, let

$$
A_k(v,s)=\frac{u_n(kv)}{u_n(ks)},\qquad \lambda=k^2/2.
$$

Monotonicity in (10) and (11) imply

$$
|A_k(v,s)|\le1,\qquad
\left|\frac{u_{n-1}(kv)}{u_n(ks)}\right|
\le\frac{ks}{\sqrt{B_n}}.
\tag{14}
$$

When differentiating the quotient, the two $n/k$ terms in (13) cancel exactly. Hence

$$
\begin{aligned}
\partial_\lambda A_k(v,s)
&=\frac i k\left[
v\frac{u_{n-1}(kv)}{u_n(ks)}
-s A_k(v,s)\frac{u_{n-1}(ks)}{u_n(ks)}\right],\\
|\partial_\lambda A_k(v,s)|
&\le\frac{s(v+s)}{\sqrt{B_n}}
\le\frac{2vs}{\sqrt{B_n}}.
\end{aligned}
\tag{15}
$$

Thus the apparent factor $1/k$ disappears in a bound uniform even as $k\downarrow0$.

## Exact Green integral

For $x=\min(r,t)$, the scalar Dirichlet Green kernel has the exact reduction-of-order representation

$$
\boxed{
G_\nu(\lambda;r,t)
=2\int_R^x A_k(r,s)A_k(t,s)\,ds.
}
\tag{16}
$$

The left solution is $u_n(kr)\int_R^r u_n(ks)^{-2}ds$. Its Wronskian with $u_n(kr)$ is $-1$, which fixes the factor $2$ for the operator $-\tfrac12\partial_r^2$. Formula (16) keeps the reflected Dirichlet part exactly.

Equations (14)–(16) prove, for every positive real energy,

$$
\begin{aligned}
|G_\nu(\lambda;r,t)|&\le2x,\\
|\partial_\lambda G_\nu(\lambda;r,t)|
&\le\frac{2}{\sqrt{B_n}}(r+t)(x^2-R^2)
\le\frac4{\sqrt{B_n}}x^2\max(r,t)
\le\frac4{\sqrt6}x^2\max(r,t).
\end{aligned}
\tag{17}
$$

No restriction on $kr$, $kt$, $kR$, or the ratio of the order to the argument was used. In particular the turning region and arbitrarily large angular order are included.

For a uniform continuity modulus, one more derivative is useful. Write

$$
b_v=\frac{u_{n-1}(kv)}{u_n(ks)},\qquad
c_v=\frac{u_{n-2}(kv)}{u_n(ks)},\qquad A=A_k(v,s).
$$

Differentiating (15) and using (13) once more gives the exact cancellation

$$
\partial_\lambda^2 A
=-k^{-2}\left[v^2c_v-2vs b_vb_s-s^2A c_s+2s^2A b_s^2\right].
\tag{18}
$$

The terms with an uncanceled $k^{-3}$ vanish. Applying (11) twice gives

$$
|c_v|\le\frac{(ks)^2}{\sqrt{B_nB_{n-1}}},\qquad
|\partial_\lambda^2 A_k(v,s)|
\le\left[\frac2{\sqrt{B_nB_{n-1}}}+\frac4{B_n}\right]v^2s^2.
\tag{19}
$$

Insert (19) and the two first derivatives into (16). Since $B_n\ge6$ and $B_{n-1}\ge3$,

$$
\boxed{
|\partial_\lambda^2G_\nu(\lambda;r,t)|
\le\left[\frac8{3\sqrt{B_nB_{n-1}}}+\frac{32}{3B_n}\right]
x^3\max(r,t)^2
\le3x^3\max(r,t)^2.
}
\tag{20}
$$

## Extension to the physical half-plane

For each fixed $n,r,t,R$, the kernel and its first two energy derivatives are analytic in the upper half-plane. Their real-axis limits at zero exist because $\nu\ge7/2$; the exact local expansion in [free radial energy regularity](free-radial-energy-regularity.md) has its first nonanalytic term at $\zeta^\nu$. This fixed-channel existence fact is not used as a source of a uniform constant.

On the negative real axis, the Dirichlet heat kernel is positive. Therefore, for $\mu>0$ and $m=0,1,2$,

$$
0\le\partial_\zeta^mG_\nu(-\mu;r,t)
\le\partial_\zeta^mG_\nu(0;r,t).
\tag{21}
$$

For example the first derivative is the positive kernel of $(H_\nu+\mu)^{-2}$, and the second derivative is twice the kernel of $(H_\nu+\mu)^{-3}$. The limits at zero are finite for fixed $r,t$; alternatively (21) follows by monotone convergence in their positive heat integrals. The bounds in (17) and (20) pass to zero and hence bound the negative real axis as well.

For fixed $n$, the finite outgoing Jost expression shows that these three kernels tend to zero on large upper energy semicircles. Every exponential has the form $e^{ik(t-r)}$ or $e^{ik(t+r-2R)}$ with nonnegative propagation length and $\operatorname{Im}k\ge0$. The rational factors tend to their free values as $|k|\to\infty$. The constants and the radius at which this asymptotic is useful may depend on $n$; that does not affect the following scalar maximum-principle argument.

Apply the maximum principle for each fixed kernel entry on an upper half-disk, and send its radius to infinity. Its real-axis bound has already been proved with a constant independent of $n$. Consequently, throughout the entire closed upper physical half-plane,

$$
\boxed{
|G_\nu(\zeta;r,t)|\le2r_<,\quad
|G_\nu'(\zeta;r,t)|\le\frac4{\sqrt{B_n}}r_<^2r_>
\le\frac4{\sqrt6}r_<^2r_>,\quad
|G_\nu''(\zeta;r,t)|\le3r_<^3r_>^2.
}
\tag{22}
$$

This step does not require a uniform large-order Jost asymptotic or an interchange of an angular limit with the maximum principle.

## Weighted bound and polynomial form lift

The weighted Hilbert–Schmidt integral for the first derivative is explicit:

$$
\begin{aligned}
\|r^{-q}G_\nu'(\zeta)r^{-q}\|_{\rm HS}^2
&\le\frac{32}{6}
\int_R^\infty r^{4-2q}\int_r^\infty t^{2-2q}\,dt\,dr\\
&=\frac{16}{6(2q-3)(2q-4)}R^{8-4q}.
\end{aligned}
\tag{23}
$$

Replacing $6$ in (23) by $B_n$ retains the angular improvement; taking the square root proves (3). The first bound in (22), integrated in the same way, gives

$$
\|G_\nu(\zeta)\|_{L^2_q\to L^2_{-q}}
\le b_0(q)R^{2-2q}.
\tag{24}
$$

Interpolation between the first derivative bound and its change controlled by the second derivative gives

$$
|G_\nu'(\zeta;r,t)-G_\nu'(\xi;r,t)|
\le C_\alpha|\zeta-\xi|^\alpha
r_<^{2+\alpha}r_>^{1+\alpha}.
\tag{25}
$$

The same explicit integration gives a uniform $L^2_q\to L^2_{-q}$ Hölder bound with radius factor $R^{4+2\alpha-2q}$ under (7). This proves norm differentiability and derivative continuity on the whole physical side, uniformly in the angular direct sum.

For the form lift take

$$
B=H_\nu+a+\kappa_q,\qquad \kappa_q=1+q^2/2.
\tag{26}
$$

Conjugation by $w=r^{\pm q}$ gives

$$
\operatorname{Re}\langle v,wBw^{-1}v\rangle
=\frac12\|v'\|^2+
\frac12\int_R^\infty\frac{\nu^2-1/4-q^2}{r^2}|v|^2\,dr
+(a+\kappa_q)\|v\|^2
\ge\frac12\|v\|_{\mathcal V_{\nu,a}}^2.
\tag{27}
$$

Bounded truncated weights justify this coercive calculation and its limit. In the norms (4), Lax–Milgram therefore gives the quantitative bounds

$$
\|B^{-1}\|_{Y_q\to L^2_q}\le2,\qquad
\|B^{-1}\|_{L^2_{-q}\to X_{-q}}\le2,
\tag{28}
$$

uniformly in $\nu,a,R\ge1$. The angular potential has stayed nonnegative throughout. If the $a$ term is omitted from (4), the same coercive lower bound still holds.

Let $c=z+\kappa_q$. The resolvent identity with the fixed massive operator yields

$$
\mathcal R'(z)
=B^{-1}\left[I+2c\mathcal R(z)+c^2\mathcal R'(z)\right]B^{-1}.
\tag{29}
$$

The middle resolvents on the right are the already bounded $L^2$ kernels. The inclusion $L^2_q\hookrightarrow L^2_{-q}$ has norm $R^{-2q}$. Thus (23), (24), and (28) prove the more precise estimate

$$
\|\mathcal R'(z)\|_{Y_q\to X_{-q}}
\le4\left[
R^{-2q}+2|c|b_0(q)R^{2-2q}+|c|^2b_1(q)R^{4-2q}
\right].
\tag{30}
$$

Since $|c|\le M_q(E)$ on the specified energy rectangle and $R\ge1$, this implies (6). Subtracting (29) at two energies transfers the Hölder modulus in (25), with a constant bounded by $C_{q,\alpha}(1+E)^2$ and radius factor $R^{4+2\alpha-2q}$ for energy differences at most one. Integrating the derivative gives (8). The ordinary incoming family obeys the same estimates by adjunction.

## Compact response and scope

For retained source columns $S:\mathbb C^d\to Y_q$ in any such direct sum,

$$
\left\|\partial_z\bigl[S^*\mathcal R(z)S\bigr]\right\|
\le\mathfrak C_q(E)R^{4-2q}\|S\|_{\mathbb C^d\to Y_q}^2.
\tag{31}
$$

The same constant times $\eta$ bounds its vertical height error. Compact support allows every fixed $q>2$; noncompact effective columns require their actual weighted source norm. For energy-dependent columns retain $S(\bar z)^*\mathcal R(z)S(z)$ and add the two differentiated source factors.

The new result is the free, all-angular, threshold-uniform derivative bound and its explicit energy dependence. Applying it to an actual Schur or filtered inverse still requires quantitative bounds for that interaction, its energy derivative, the source columns and the inverse factor. None of those constants, a zero-free matching determinant, or an eigenvalue exclusion is supplied by the free estimate. The earlier small symmetric weight obstruction remains: this proof uses $q>2$, not the old $1<s<5/4$ scale.
