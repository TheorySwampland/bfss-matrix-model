# Radius-dependent projected charge bound

## Review scope

The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. This note independently checks the projected-charge transfer proposed in task 19 and proves fixed-order angular moment bounds on the actual fixed Gram cap. It uses the positive partial trace constructed in [projected matrix heat](complete-block-charge-gt-check18.md). It does not remove the axial-radius weight: the [fixed-cap obstruction](../work/complete-block-fixed-cap-heat.md) rules out that stronger uniform conclusion.

## Exact charge transfer

Let the slow space be \(\mathscr H_s=L^2(\mathcal B;\mathcal F_s)\), with its complete residual action \(U_s\), and let \(V_f\) act on the fixed fast space \(\mathcal K_f\). Write \(P\) for the total invariant projection. Let

\[
E=M_{T(B)}\ge0,\qquad
T(gB)=V_f(g)T(B)V_f(g)^*,\qquad
Q=\operatorname{Tr}_f(PEP).
\tag{1}
\]

Assume the fiber heat traces have the uniform bound needed for the established positive partial trace. Covariance implies \([P,E]=0\), so \(0\le PEP\le E\). Let \(S_\pi\) be the entire slow isotypic projection, including orbital and fermion multiplicity, and let \(F_{\pi^*}\) be the fast projection onto the conjugate type. The invariant-pairing identity is

\[
(S_\pi\otimes I)P=(S_\pi\otimes F_{\pi^*})P.
\tag{2}
\]

Set \(A=S_\pi\otimes F_{\pi^*}\). Both tensor factors commute with \(P\), and (2) gives

\[
\begin{split}
(S_\pi\otimes I)PEP(S_\pi\otimes I)
&=APEPA\\
&\le AEA.
\end{split}
\tag{3}
\]

Positive partial trace and its bimodule property for bounded slow operators therefore yield

\[
\boxed{
S_\pi Q S_\pi
\le S_\pi M_{t_\pi}S_\pi,
\qquad
t_\pi(B)=\operatorname{Tr}_f(F_{\pi^*}T(B)F_{\pi^*}).
}
\tag{4}
\]

The bimodule property follows directly from finite positive basis sums before their monotone limit. No commutation of the orbital projection \(S_\pi\) with \(E\) is asserted or used. Moreover \(t_\pi\) is invariant under the slow group action, by covariance and commutation of \(F_{\pi^*}\) with \(V_f(g)\). Thus \(M_{t_\pi}\) commutes with \(S_\pi\). Since \(Q\) is equivariant, its different slow isotypes have no off-diagonal blocks.

For a positive residual Casimir \(C_f\), denote its eigenvalue on \(\pi^*\) by \(c_\pi\); the slow conjugate type has the same eigenvalue. Any invariant bound

\[
\operatorname{Tr}_f\!\left(T(B)^{1/2}(1+C_f)^pT(B)^{1/2}\right)
\le W_p(B)
\tag{5}
\]

implies, first on finite sums of slow isotypes and then by positive form closure,

\[
\boxed{Q\le M_{W_p}(1+C_s)^{-p}.}
\tag{6}
\]

The right-hand side is a positive possibly unbounded operator because its two factors strongly commute. Formula (6) is a radius-weighted statement and is not a scalar operator-norm envelope on the unbounded axial base.

## Actual capped oscillator

Use the actual complete-block fast boson space with its physical real Hilbert--Schmidt metric and its fixed cap

\[
\mathcal C_\tau=
\left\{Y=(Y_2,\ldots,Y_9):\sum_{\mu=2}^9Y_\mu^2<\tau^2 I_N\right\}.
\tag{7}
\]

This is a bounded invariant open set. Smoothness of its boundary is not assumed. Put

\[
K=-\frac1{2N}\Delta_{\mathcal C_\tau}^{\rm D},\qquad
V_B(Y)=\frac N2\sum_{\mu=2}^9\|[B_1,Y_\mu]\|_{\rm HS}^2,
\qquad h_B=K+V_B-E_0(B)\ge0.
\tag{8}
\]

Here \(E_0\) is the unrestricted oscillator zero-point energy. All \(D=8d_f\) real oscillator frequencies are at least \(r>0\). Dirichlet restriction and min--max give

\[
Z_B(t):=\operatorname{Tr}e^{-t h_B}
\le (1-e^{-tr})^{-D}.
\tag{9}
\]

The potential is bounded at every fixed \(B\), so \(D(h_B)=D(K)\). The spectrum is discrete on this bounded cap.

Choose a Hilbert--Schmidt orthonormal basis \(t_a\), \(1\le a\le g=\dim H\), of the residual Hermitian Lie algebra. Let \(X_a\) be the skew-adjoint infinitesimal generator on fast boson wavefunctions and let \(C_b=-\sum_aX_a^2\) be its positive Casimir. The crucial direct Gram estimate is

\[
\begin{split}
\sum_\mu\|[t,Y_\mu]\|_{\rm HS}^2
&\le4\operatorname{Tr}\!\left(t^2\sum_\mu Y_\mu^2\right)
\le4\tau^2\|t\|_{\rm HS}^2,\\
\sum_a|X_a f(Y)|^2&\le4\tau^2|\nabla f(Y)|^2,\\
q_{C_b}[f]&\le a\,q_K[f],\qquad a:=8N\tau^2.
\end{split}
\tag{10}
\]

The second line uses the operator norm of the linear map \(t\mapsto(i[t,Y_\mu])_\mu\), rather than its Hilbert--Schmidt norm. This is why no extra factor \(N\) or \(g\) occurs. The first inequality follows from \(\|tY-Yt\|^2\le2\|tY\|^2+2\|Yt\|^2\) and summation. The estimate extends from compact smooth functions to \(H_0^1(\mathcal C_\tau)\). In particular \(D(K)\subset D(X_a)\) for every \(a\).

## Angular potential derivative

Let \(\rho=\|B_1\|_{\rm HS}\). The same Gram estimate gives

\[
0\le V_B(Y)\le M(B),\qquad M(B):=2N\tau^2\rho^2.
\tag{11}
\]

Under a residual rotation of \(Y\), one can move the inverse rotation to \(B_1\). Since \(\|t_a\|_{\rm op}\le1\), each derivative of the conjugated \(B_1\) has Hilbert--Schmidt norm at most twice the preceding one. The polarized Gram inequality is

\[
\left|\sum_\mu\langle[B,Y_\mu],[C,Y_\mu]\rangle\right|
\le4\tau^2\|B\|_{\rm HS}\|C\|_{\rm HS}.
\tag{12}
\]

Applying the product rule to the two background factors consequently proves, for every word \(I\) of length \(j\),

\[
\|X_I V_B\|_\infty\le4^jM(B).
\tag{13}
\]

These estimates are on the original cap. No coordinate squeeze or cap replacement enters. Alternatively one may use \(M=N^2\tau^2\|\Omega(B)\|^2/2\), with the same derivative constants, but (11) retains the sharper direct radius dependence.

For later conversion to radius alone, let the eigenvalues of \(B_1\) be increasingly ordered. The positive cross gaps form a subset of all positive pair gaps, and hence

\[
E_0(B)=8\sum_{\text{cross }i<j}(\lambda_j-\lambda_i)
\le8\sqrt{\frac{N(N^2-1)}3}\,\rho.
\tag{14}
\]

The last step is Cauchy--Schwarz with the coefficient vector \((2i-N-1)_{i=1}^N\), whose squared norm is \(N(N^2-1)/3\). Retaining the exact \(E_0(B)\) is also valid.

## Domain argument

Every eigenfunction of \(h_B\) has angular derivatives of all orders in \(D(K)\). This assertion uses the invariant cap and group difference quotients, and therefore does not require smooth-boundary elliptic regularity.

Indeed the group unitaries \(U_s\) preserve \(D(K)\) and commute with \(K\). Suppose \(\phi=X_I\psi\in D(K)\), where \(h_B\psi=\lambda\psi\), and all words through length \(|I|\) are already in \(D(K)\). Differentiating at the previously justified orders gives

\[
(h_B-\lambda)\phi=F_I,
\tag{15}
\]

where \(F_I\) is a sum of products of bounded smooth angular derivatives of \(V_B\) and words on \(\psi\) of length at most \(|I|-1\). The empty-word case is \(F_\varnothing=0\). By (10), \(\phi\in D(X_a)\). Every factor in \(F_I\) also has the needed first angular derivative: differentiating its wavefunction word gives a word of length at most \(|I|\). Thus \(F_I\in D(X_a)\).

Fix this generator and set \(\delta_s=(U_s-I)/s\), and write \(V_s\) for the multiplication function defined by \(U_sM_VU_s^*=M_{V_s}\). Since \(\delta_s\phi\in D(K)\), the exact equation is

\[
(h_B-\lambda)\delta_s\phi
=\delta_sF_I-\frac{V_s-V}{s}\,U_s\phi.
\tag{16}
\]

As \(s\to0\), every term on the right converges in \(L^2\), by angular differentiability of \(F_I\) and uniform convergence of the potential difference quotient. Also \(\delta_s\phi\to X_a\phi\) in \(L^2\). Since \(V\) is bounded, (16) implies convergence of \(K\delta_s\phi\) in \(L^2\). Closedness of \(K\) proves \(X_a\phi\in D(K)\) and the differentiated equation. This closes the induction. The same calculation establishes all commutator identities used below.

## Moment recurrence

For a normalized eigenfunction \(h_B\psi=\lambda\psi\), define

\[
S_k=\sum_{|I|=k}\|X_I\psi\|^2
=\langle\psi,C_b^k\psi\rangle,\qquad S_0=1.
\tag{17}
\]

The equality follows because the Casimir commutes with each generator; the Hilbert--Schmidt inner product on the residual Lie algebra is Ad-invariant. Apply (10) to all words of length \(k\), insert their differentiated eigenvalue equations, and drop the nonnegative potential. The product rule and Cauchy--Schwarz give

\[
S_{k+1}\le a\left[(\lambda+E_0)S_k+
\sqrt{S_k}\sum_{j=1}^k\binom kj(4\sqrt g)^jM\sqrt{S_{k-j}}\right].
\tag{18}
\]

For clarity, the factor \(g^{j/2}\) is the square root of the number of length-\(j\) potential-derivative words. For each of the \(\binom kj\) placements of these derivatives, the squared sum over all words factors into the potential derivative sum and the remaining wavefunction word sum. Thus no commutativity of the generators is assumed in the product rule.

Fix an integer \(p\ge1\) and set

\[
\begin{split}
B_p(B)&:=M(B)\left[(1+4\sqrt g)^{p-1}-1\right],\\
L_p(\lambda;B)&:=1+a\bigl(\lambda+E_0(B)+B_p(B)\bigr).
\end{split}
\tag{19}
\]

Then (18), \(2uv\le u^2+v^2\), and induction show

\[
S_k\le L_p(\lambda;B)^k\qquad(0\le k\le p).
\tag{20}
\]

Indeed the sum of the coefficients multiplying \(\sqrt{S_kS_{k-j}}\) is at most \(B_p\), and \(L_p\ge1\). The resulting coefficient is at most \(a(\lambda+E_0+B_p)\le L_p\). For the first moment alone, (18) gives the sharper \(S_1\le a(\lambda+E_0)\).

Expanding the polynomial in \(\lambda\), using
\(\lambda^j e^{-t\lambda}\le(2j/(et))^j e^{-t\lambda/2}\) for \(j\ge1\), and applying (9) proves

\[
\boxed{
\operatorname{Tr}\!\left(e^{-t h_B/2}C_b^p e^{-t h_B/2}\right)
\le
\left[1+a\left(E_0+B_p+\frac{2p}{et}\right)\right]^p
(1-e^{-tr/2})^{-D}.
}
\tag{21}
\]

The initial trace meaning is the positive spectral sum over \(h_B\) eigenvectors. The all-order bound also makes the unsandwiched product trace class if that notation is desired. The sharper first moment is

\[
\operatorname{Tr}\!\left(e^{-t h_B/2}C_b e^{-t h_B/2}\right)
\le a\left(E_0+\frac2{et}\right)(1-e^{-tr/2})^{-D}.
\tag{22}
\]

For \(p=1\), the radius dependence is linear through \(E_0\). For each fixed \(p\ge2\), (21) is polynomial of degree at most \(2p\) in \(\rho\). The constants are deliberately coarse and do not constitute useful uniform growth control as \(p\) or rank increases.

## Complete fast fermion

Let \(C_F\) be the residual Casimir on the finite fast fermion module, put \(\kappa_F=\|C_F\|\), and retain the fixed invariant fermion number \(N_F^0\). The full fast generator is the sum of its boson and fermion generators. Consequently

\[
C_f\le2C_b+2C_F\le2C_b+2\kappa_F.
\tag{23}
\]

Here \(C_f\), \(C_b\), and \(C_F\) strongly commute: the latter two Casimirs commute with all generators on their respective factors. Thus positive integer powers of (23), after adding one, are legitimate joint-spectral inequalities. This commutation is essential; general operator power monotonicity is not being invoked.

For

\[
T_t(B)=e^{-t[h_B+\theta rN_F^0]},\qquad
Z_F(t)=(1+e^{-t\theta r})^{D},
\tag{24}
\]

equations (20)--(23) yield an explicit choice in (5):

\[
\boxed{
W_p(B)=Z_F(t)(1-e^{-tr/2})^{-D}
\left[3+2\kappa_F+
2a\left(E_0(B)+B_p(B)+\frac{2p}{et}\right)\right]^p.
}
\tag{25}
\]

For \(p=1\), one may replace the bracket by
\(1+2\kappa_F+2a(E_0+2/(et))\), using (22). The complete fast Fock factor is retained. The slow module, including its relative-center fermions, remains inside the slow space and is not counted again in (24).

Combining (6) and (25) gives a proved radius-dependent polynomial slow-charge envelope on the actual cap. Pairing it with the actual slow Gibbs operator requires a separate finite weighted trace estimate; no pointwise positivity of its matrix-valued character is needed. Neither this note nor the charge-transfer step removes that remaining thermal task or establishes the full rank-first BFSS limits.

## Exponential degree refinement

The same cap also admits an exponential degree estimate with a quadratic radius cost. This strengthens the polynomial moment envelope above. On the root-lattice representation category generated by the actual fast coordinates and fixed-vacuum fermion modes, every highest weight has a unique integral representative \(\lambda\in\mathbb Z^N\) with \(\sum_i\lambda_i=0\). Define

\[
p_\lambda=\frac12\|\lambda\|_1\in\mathbb N_0,
\qquad \mathcal D_b\big|_\lambda=p_\lambda.
\tag{26}
\]

The residual highest-weight ordering is only within each block. Every weight of an irreducible representation lies in the convex hull of its block Weyl orbit; convexity and Weyl invariance of the \(\ell^1\) norm therefore imply tensor subadditivity of \(p\), and taking duals preserves \(p\). Each fast coordinate carries a root \(e_i-e_j\), of degree one. Consequently every type in its quadratic polynomial module has degree at most two. Multiplication by \(V_B\) can only connect degrees differing by at most two: tensor subadditivity gives one inequality, and self-adjointness gives the reverse.

Write \(P_d\) for the degree-\(d\) projection. The bounded band decomposition is

\[
V=\sum_{j=-2}^2 V_j,\qquad
V_j=\sum_dP_{d+j}VP_d,\qquad
\|V_j\|\le M,\qquad V_j^*=V_{-j}.
\tag{27}
\]

The norm estimate uses orthogonality of both the input and output degree blocks for each fixed shift \(j\). Define the bounded operator \(V_u:=\sum_{j=-2}^2e^{uj}V_j\), without initially invoking an unbounded similarity. For \(u\ge0\), positivity of \(V\) implies

\[
\operatorname{Re}V_u\ge-\eta(u)M,
\qquad
\eta(u)=2(\cosh u-1)+2(\cosh2u-1).
\tag{28}
\]

The exact residual Casimir formula is
\(c_H(\lambda)=\|\lambda\|^2+\sum_b\sum_{i=1}^{n_b}(n_b+1-2i)\lambda_{b,i}\).
Its Weyl term is nonnegative for the block-dominant weight. The global sum-zero representative removes the scalar direction omitted from \(\mathfrak h\). Therefore (10) gives

\[
\mathcal D_b^2\le\frac N4C_b\le2N^2\tau^2K,
\qquad [K,\mathcal D_b]=0.
\tag{29}
\]

For completeness, the weighted heat argument can be proved entirely through finite-dimensional approximations. Compress to a finite spectral projection of \(K\), which commutes with the group and \(\mathcal D_b\). Positivity, the five bands, and every displayed constant are preserved. For \(s\ge0\), set \(A_n=e^{s\mathcal D_b/n-\beta K/n}\). The exact finite-dimensional product identity is

\[
e^{s\mathcal D_b}(e^{-\beta K/n}e^{-\beta V/n})^n
=\prod_{i=1}^n\left[A_n e^{-\beta V_{s(n-i)/n}/n}\right].
\tag{30}
\]

The factors are in increasing order of \(i\). In the finite compression, \(V_u=e^{u\mathcal D_b}Ve^{-u\mathcal D_b}\), so (30) is an ordinary matrix identity. Equation (28) bounds the norm of each second factor by \(e^{\beta\eta(s)M/n}\). Schatten Hölder and the matrix Trotter limit yield

\[
\begin{split}
\operatorname{Tr}\!\left(e^{s\mathcal D_b}e^{-\beta(K+V)}\right)
&\le e^{\beta\eta(s)M}\operatorname{Tr}e^{s\mathcal D_b-\beta K}\\
&\le e^{\beta\eta(s)M+s^2N^2\tau^2/\beta}
\operatorname{Tr}e^{-\beta K/2}.
\end{split}
\tag{31}
\]

For the last step, (29) gives \(s\mathcal D_b-\beta K/2\le s^2N^2\tau^2/\beta\). The finite spectral compressions of the heat semigroup converge strongly to the original one, as follows directly from the bounded-potential Dyson expansion. Taking finite diagonal sums in a common \(K,\mathcal D_b\) eigenbasis and then their supremum proves positive weighted-trace lower semicontinuity. The right-hand traces of the compressed free operator are bounded by the full trace. Thus (31) passes to the actual capped infinite-dimensional space; its left side has the positive weighted-sandwich meaning. No global boundedness of \(e^{s\mathcal D_b}\) is assumed.

In fermion occupation \(q\), tensor subadditivity gives \(p_F\le q\). The total degree \(\mathcal D_f\) commutes with \(\mathcal D_b\) and \(N_F^0\), and satisfies \(\mathcal D_f\le\mathcal D_b+N_F^0\). Therefore the complete fast moment obeys

\[
\begin{split}
\operatorname{Tr}_f\!\left(e^{s\mathcal D_f}T_\beta(B)\right)
&\le \mathcal C_{\beta,s}
\exp\!\left[\beta E_0(B)+2\beta\eta(s)N\tau^2\rho^2\right],\\
\mathcal C_{\beta,s}
&=e^{s^2N^2\tau^2/\beta}
\operatorname{Tr}e^{-\beta K/2}
\left(1+e^{s-\beta\theta r}\right)^D.
\end{split}
\tag{32}
\]

The free capped trace is finite, and may be bounded by the Dirichlet heat-kernel estimate \(|\mathcal C_\tau|(N/(\pi\beta))^{D/2}\). This bound retains every fast fermion occupation and uses the invariant vacuum specified in the actual comparison family.

Finally (4), with the exponential degree moment in place of (5), proves

\[
\boxed{
Q_{\beta,\theta}
\le\mathcal C_{\beta,s}
M_{\exp[\beta E_0(B)+2\beta\eta(s)N\tau^2\rho^2]}
e^{-s\mathcal D_s}.
}
\tag{33}
\]

All multiplication weights are invariant and hence commute with the slow degree. Absorption of the quadratic radius factor into a particular slow heat trace remains a separate condition. The estimate does not contradict the fixed-cap obstruction, since its multiplier diverges with axial radius.

## Check status

The transfer proof was checked independently of the angular calculation. A further independent agent derived the moment recurrence, its heat consequence, and the difference-quotient domain induction. Its less sharp frequency-based potential constant was replaced here by the directly verified Gram-radius constant (11)--(13). The exponential-degree refinement proposed by the parent agent was independently checked twice: the representation band, Casimir normalization, fermion tensor degree, exact weighted Trotter product, accretive norm estimate, and Galerkin passage all pass. The final proof has no identified mathematical correction. This independent support was written before the main task-19 draft was supplied; the completed full audit of that main theorem now lives in the [canonical review](../work/complete-block-slow-charge-review.md).
