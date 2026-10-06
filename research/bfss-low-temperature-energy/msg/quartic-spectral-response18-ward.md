# Spectral response Ward identity

The traceless odd-power single-flavor field has an exact full-singlet quantum Ward identity. Its kinetic form and quartic response are nonnegative, the complete Yukawa variation has an absorbable remainder of order \(N^2\), and the quantum divergence correction is explicit. For the seventh-power field, the established estimates still give kinetic stress of order \(N^5\); a bound of order \(N^3\) for its excess over the quartic response would be equivalent to the proposed eighth single-trace moment of order \(N^2\). No such improvement is proved here.

The [entry](../ENTRY.md), [problem](../input/problem.md), [response task](quartic-response-task18.md), [physical separated pin](../work/physical-separated-pin.md), and [earlier single-trace response](single-trace-moment-response18.md) were read in full. The [cubic stress proof](single-trace-stress-response18.md) was also read in full. The present derivation retains the exact physical trace and every fermion, and uses the proved [mixed moment hierarchy](quartic-corner-moment18.md) only for integrability and its stated rank bounds.

## Field and core identity

Write \(H=T+V+F+M\), where \(F\) denotes the original Yukawa term, \(T=-\Delta/(2N)\), and \(M=Nm^2R^2/2\). Fix an odd integer \(r=2p-1\ge3\), and define

\[
f_{r,I}(X)=P_0(X_I^r),
\quad P_0Y=Y-\frac{\operatorname{Tr}Y}{N}I_N,
\quad A_{r+1}=\sum_{I=1}^9\operatorname{Tr}X_I^{r+1}.
\tag{1}
\]

Each component depends on one flavor only. The field is equivariant and is the Euclidean gradient, on the traceless configuration space, of \(A_{r+1}/(r+1)\). Let \(J_r=Df_r\), and define the nonnegative kinetic form

\[
\mathcal T_r=\frac1N\sum_{I,a,b}P_I^a(J_r(X_I))_{ab}P_I^b,
\quad
\mathcal B_r=f_r\cdot\nabla V,
\quad
\mathcal F_r=f_r\cdot\nabla F,
\quad
\mathcal Q_r=\frac1{4N}\Delta\operatorname{div}f_r.
\tag{2}
\]

The unbounded polynomial field is initially used only on the smooth invariant core. With the symmetric differential expression \(D_r=(f_r\cdot P+P\cdot f_r)/2\), the exact core identity is

\[
i[H,D_r]
=\mathcal T_r-\mathcal Q_r-\mathcal B_r
-Nm^2A_{r+1}-\mathcal F_r.
\tag{3}
\]

The kinetic product rule gives the first two terms; in particular the quantum correction is \(-\Delta\operatorname{div}f_r/(4N)\), not zero. Every multiplication potential contributes its negative directional derivative. The trace subtraction vanishes in the mass derivative because \(\operatorname{Tr}X_I=0\). Equation (3) is not yet a claim about an unbounded thermal commutator or a complete polynomial flow; the actual-Gibbs identity is justified below by complete regularized flows.

## Positive Jacobian and quartic response

In an eigenbasis of one Hermitian matrix \(X\), the quadratic form of its projected derivative on a traceless Hermitian direction \(Y\) is

\[
\operatorname{Tr}(YJ_r(X)Y)
=\sum_{a,b}h_r^{[1]}(x_a,x_b)|Y_{ab}|^2,
\quad
h_r^{[1]}(a,b)=r\int_0^1((1-t)a+tb)^{r-1}\,dt\ge0.
\tag{4}
\]

The trace projection disappears from this quadratic pairing. Therefore \(J_r\ge0\), and \(\mathcal T_r\) is a nonnegative weighted kinetic form. This is convexity of the one-flavor trace polynomial; no joint convexity of the full commutator potential is assumed.

The independently checked force normalization gives

\[
\mathcal B_r
=N\sum_{I,J}\operatorname{Re}\operatorname{Tr}
\bigl([X_I,X_J]^*[X_I^r,X_J]\bigr).
\tag{5}
\]

For a fixed \(I,J\), diagonalizing \(X_I\) turns its trace into

\[
\sum_{a,b}(x_a-x_b)(x_a^r-x_b^r)|(X_J)_{ab}|^2\ge0.
\]

Scalar subtraction contributes no commutator. The divided difference is at most \(r\|X_I\|_{\rm op}^{r-1}\), so

\[
0\le\mathcal B_r\le4rR^{r-1}V,
\qquad
\langle\mathcal B_{2p-1}\rangle_\rho=O_{p,m,I}(N^{p+1}).
\tag{6}
\]

The last conclusion uses the actual mixed hierarchy, not a pointwise replacement of the kinetic term by a classical temperature.

## Exact divergence

For one matrix set \(s_j=\operatorname{Tr}X^j\), with \(s_0=N\) and \(s_1=0\). Completeness in the orthonormal traceless Hermitian basis is

\[
\sum_a t^aAt^a=\operatorname{Tr}(A)I_N-\frac AN.
\]

It gives the exact formulas

\[
\begin{gathered}
\operatorname{div}(P_0X^r)
=\sum_{a+b=r-1}s_as_b-\frac rN s_{r-1},\\
\Delta s_j
=j\left[\sum_{a+b=j-2}s_as_b-\frac{j-1}{N}s_{j-2}\right]
\quad(j\ge2),\\
\nabla s_i\cdot\nabla s_j
=ij\left[s_{i+j-2}-\frac{s_{i-1}s_{j-1}}N\right]
\quad(i,j\ge1).
\end{gathered}
\tag{7}
\]

The first line is also \(\Delta\operatorname{Tr}X^{r+1}/(r+1)\). Apply the product rule to it using the other two lines. Symmetry of the resulting triple convolution gives

\[
\boxed{
\begin{aligned}
\Delta\operatorname{div}(P_0X^r)
={}&\frac{4r}{3}\sum_{a+b+c=r-3}s_as_bs_c
-\frac{2r(r-1)}N\sum_{a+b=r-3}s_as_b\\
&+r(r-1)(r-2)\left(\frac13+\frac1{N^2}\right)s_{r-3}.
\end{aligned}}
\tag{8}
\]

All convolution indices are nonnegative. To see the coefficients explicitly, the Laplacians falling on a single factor in the product sum produce the triple coefficient \(2(a+b+2)\); averaging it over the three indices with total \(r-3\) gives \(4r/3\). The scalar cross-gradient sum is \(2\sum_{a=1}^{r-2}a(r-1-a)=r(r-1)(r-2)/3\). The two negative double-convolution contributions from the product terms combine to \(-r(r-1)/N\), and the Laplacian of \(-rs_{r-1}/N\) supplies the same coefficient once more, together with the final \(N^{-2}\) scalar term. The third and fifth powers reproduce

\[
\mathcal Q_3=\frac{9(2N^2-3)(N^2-1)}{2N^2},
\qquad
\mathcal Q_5=\left(5N-\frac{15}{N}+\frac{15}{N^3}\right)R^2.
\tag{9}
\]

For the seventh power, the one-matrix divergence and its Laplacian are

\[
\begin{aligned}
\operatorname{div}(P_0X^7)
&=\left(2N-\frac7N\right)s_6+2s_2s_4+s_3^2,\\
\Delta\operatorname{div}(P_0X^7)
&=\left(28N^2-98+\frac{210}{N^2}\right)s_4
+\left(28N-\frac{84}{N}\right)s_2^2.
\end{aligned}
\tag{10}
\]

Thus, with \(B_4=\sum_I(\operatorname{Tr}X_I^2)^2\),

\[
\boxed{
\mathcal Q_7
=\left(7N-\frac{49}{2N}+\frac{105}{2N^3}\right)A_4
+\left(7-\frac{21}{N^2}\right)B_4.}
\tag{11}
\]

Both coefficients are positive for \(N\ge2\). Two useful bounds, with distinct justifications, are

\[
0\le\mathcal Q_7\le7NA_4+7R^4,
\qquad
4NA_4\le\mathcal Q_7\le14NA_4.
\tag{12}
\]

The first uses \(B_4\le R^4\). The second upper bound uses \(B_4\le NA_4\), separately on each flavor. Its lower bound follows because the first coefficient minus \(4N\) is \((6N^4-49N^2+105)/(2N^3)>0\), whose numerator is a positive quadratic in \(N^2\) with discriminant \(-119\). In particular \(\langle\mathcal Q_7\rangle=O(N^3)\) follows from known moments, while \(\langle\mathcal Q_7\rangle=O(N^2)\) would itself be equivalent to the still-missing \(\langle A_4\rangle=O(N)\).

More generally, for odd \(r\ge5\), (8) and \(|s_j|\le R_I^j\) for \(j\ge2\), where \(R_I^2=\operatorname{Tr}X_I^2\), give

\[
|\mathcal Q_r|\le C_rNR^{r-3},
\qquad
\langle|\mathcal Q_{2p-1}|\rangle_\rho
=O_{p,m,I}(N^{p-1})\quad(p\ge3).
\tag{13}
\]

One permissible constant is \(C_r=r(r-1)(r-2)\). A nonzero term in the triple convolution has at most two zero indices, and a nonzero term in the double convolution has at most one; terms with an index one vanish. These observations prove (13), including the flavor sum. No positivity of the general polynomial (8) is required for this bound.

## Complete Yukawa variation

For a single original fermion direction, the full CAR norm is \(\|F_I(Y)\|=8\sum_{a<b}|y_a-y_b|\). Put \(t=r+1=2p\), \(w_a=2a-N-1\), and \(S_t(N)=\sum_a|w_a|^t\). Ordering the eigenvalues of \(X_I\), odd-power monotonicity and Hölder give

\[
\|F_I(P_0X_I^{t-1})\|
\le8S_t(N)^{1/t}(\operatorname{Tr}X_I^t)^{(t-1)/t}.
\tag{14}
\]

The one-direction coefficient is sharp, with eigenvalues proportional to \(w_a\); their sum is zero. Sum over nine flavors and apply Hölder once more. Midpoint convexity on the intervals of length two partitioning \([-N,N]\) gives \(S_t(N)\le N^{t+1}/(t+1)\), and hence

\[
\|\mathcal F_{t-1}\|
\le8\left(\frac9{t+1}\right)^{1/t}
N^{1+1/t}A_t^{(t-1)/t}.
\tag{15}
\]

No joint sharpness over gamma directions is asserted. Optimal scalar Young absorption yields, for every \(\varepsilon>0\),

\[
\boxed{
\|\mathcal F_{t-1}\|
\le\varepsilon Nm^2 A_t
+\frac{9\,8^t(t-1)^{t-1}}
{t^t(t+1)\varepsilon^{t-1}m^{2t-2}}N^2.}
\tag{16}
\]

At the required eighth moment this simplifies to

\[
\boxed{
\|\mathcal F_7\|
\le8N^{9/8}A_8^{7/8}
\le\varepsilon Nm^2A_8
+\frac{7^7}{\varepsilon^7m^{14}}N^2.}
\tag{17}
\]

The scalar trace subtraction does not change eigenvalue differences. All estimates use the complete original fermion fiber, with no occupation or charge restriction.

## Complete regularized flow

To justify the quantum Gibbs identity, define

\[
h_{r,L}(t)=\int_0^t
\frac{r s^{r-1}}{(1+s^2/L^2)^{(r-1)/2}}\,ds,
\qquad
f_{r,L,I}=P_0h_{r,L}(X_I).
\tag{18}
\]

The function is odd, monotone, smooth, and globally Lipschitz. Its derivatives satisfy, with \(u=t^2/L^2\),

\[
\begin{gathered}
0\le h'_{r,L}(t)\le rL^{r-1},
\qquad h'_{r,L}(t)\uparrow r t^{r-1},
\qquad |h_{r,L}(t)|\le|t|^r,\\
h'''_{r,L}(t)
=r(r-1)t^{r-3}
\frac{(r-2)-3u}{(1+u)^{(r+3)/2}},
\qquad
|h'''_{r,L}(t)|\le r(r-1)(r-2)|t|^{r-3}.
\end{gathered}
\tag{19}
\]

For \(r\ge5\), the last estimate follows by bounding the numerator by \((r-2)(1+u)\). For \(r=3\), use \(|1-3u|\le(1+u)^3\). At each fixed \(N,L\), all scalar derivatives needed for the kinetic product rule are globally bounded. Their matrix derivatives are bounded at that fixed rank by their divided-difference representations.

The equivariant globally Lipschitz field has a complete flow with at most linear coordinate growth. Its unitary coordinate pullback, including the Jacobian half-density, acts trivially on fermions and commutes with the full gauge action. Thus it preserves the physical Hilbert space. It also preserves the original form domain: the kinetic pullback is locally bounded by a fixed multiple of \(T+1\), the radius grows by a bounded factor, and the commutator estimate

\[
\|[h_{r,L}(X),Y]\|_{\rm HS}
\le rL^{r-1}\|[X,Y]\|_{\rm HS}
\]

bounds the logarithmic variation of the quartic form. In particular the complete flow gives \(V\) bounds by factors \(e^{4rL^{r-1}|s|}\) over a flow time \(s\). The linear Yukawa form is controlled by the radius. These comparisons give a common form domain and locally uniform form bounds for differentiating the actual Gibbs energy along this entropy-preserving physical unitary family.

## Uniform quantum correction

For a smooth scalar \(h\), the one-matrix divergence is the symmetric eigenvalue function

\[
g(\lambda)=\left(1-\frac1N\right)\sum_i h'(\lambda_i)
+2\sum_{i<j}\int_0^1h'((1-s)\lambda_i+s\lambda_j)\,ds.
\tag{20}
\]

If \(|h'''|\le c_0\) on the spectral interval, differentiating under the integrals gives diagonal Hessian bound \(c_0((2N+1)/3-1/N)\) and off-diagonal bound \(c_0/3\). Hence \(\|D^2g\|_{\rm op}\le c_0(N-1/N)\). The traceless Hermitian radial Laplacian is

\[
\Delta g=\operatorname{Tr}\left[\left(I-\frac{\mathbf1\mathbf1^{\mathsf T}}N\right)D^2g\right]
+2\sum_{i<j}\frac{\partial_i g-\partial_j g}{\lambda_i-\lambda_j}.
\tag{21}
\]

The diagonal term comes from the traceless diagonal directions; the two real off-diagonal directions for each pair give the displayed quotient. Symmetry under exchanging \(\lambda_i,\lambda_j\) bounds each quotient by the Hessian operator norm, with continuous interpretation at collisions. Thus \(|\Delta g|\le c_0(N^2-1)^2/N\).

For (18), equation (19) permits \(c_0=r(r-1)(r-2)\|X_I\|_{\rm op}^{r-3}\). The same bound applies along the eigenvalue-exchange segment used for the quotient. Consequently

\[
|\mathcal Q_{r,L}(X)|
\le\frac{r(r-1)(r-2)(N^2-1)^2}{4N^2}
\sum_{I=1}^9\|X_I\|_{\rm op}^{r-3}.
\tag{22}
\]

For \(r=3\) the sum is nine. This is a polynomial dominator independent of \(L\), integrable by the proved radial moments. Its rank bound may be weaker than the exact limit (13); only domination for the cutoff limit is needed here.

## Actual Gibbs passage

Let \(\mathcal T_{r,L},\mathcal B_{r,L},\mathcal F_{r,L},\mathcal Q_{r,L}\) denote the analogues of (2), and put \(A_{r,L}=\sum_I\operatorname{Tr}(X_Ih_{r,L}(X_I))\). At each fixed \(N,L\), Gibbs variation along the complete physical flow proves

\[
Nm^2\langle A_{r,L}\rangle
+\langle\mathcal B_{r,L}+\mathcal F_{r,L}\rangle
=\langle\mathcal T_{r,L}\rangle-\langle\mathcal Q_{r,L}\rangle.
\tag{23}
\]

Differentiation is justified by the common form estimates above. Concretely, with \(a_L=rL^{r-1}\), the varying terms are bounded by \(2a_LT\), \(4a_LV\), \(2a_LM\), a fixed-rank multiple of \(a_LR\), and a bounded fixed-\(N,L\) quantum correction. The kinetic derivative includes the actual half-density contribution. Stationarity follows from the physical Gibbs variational principle; it is not cyclicity of the unbounded expression in (3).

The derivatives \(h'_{r,L}\) increase pointwise, so the divided differences \(h_{r,L}^{[1]}(a,b)=\int_0^1h'_{r,L}((1-t)a+tb)\,dt\) do too. Thus \(A_{r,L}\), \(\mathcal B_{r,L}\), and the kinetic quadratic forms increase to their polynomial limits. The quartic limit is integrable by (6). The Yukawa term is dominated by

\[
\|\mathcal F_{r,L}(X)\|\le8(N-1)\sum_I\operatorname{Tr}|X_I|^r,
\]

which is integrable by radial moments. The correction converges pointwise to (8), with dominator (22). Equation (23) therefore bounds the increasing kinetic expectations uniformly in \(L\) at each fixed rank, proving finiteness of their limit before the cutoff is removed. Monotone and dominated convergence give the exact original-Gibbs identity

\[
\boxed{
Nm^2\langle A_{r+1}\rangle_\rho
+\langle\mathcal B_r+\mathcal F_r\rangle_\rho
=\langle\mathcal T_r\rangle_\rho
-\langle\mathcal Q_r\rangle_\rho.}
\tag{24}
\]

This proof uses only singlet-preserving generators and the ordinary complete physical Gibbs state. It introduces no charged intermediate thermal trace. The existing moment scales, (6), (13), and (16) imply only \(\langle\mathcal T_{2p-1}\rangle=O_{p,m,I}(N^{p+1})\).

## Seventh-power reduction

Define the finite thermal excess \(\mathcal E_7=\mathcal T_7-\mathcal B_7\). Equations (11), (17), and (24) imply, for each fixed \(0<\varepsilon<1\),

\[
\begin{aligned}
(1-\varepsilon)Nm^2\langle A_8\rangle
-C_{\varepsilon,m}N^2
&\le\langle\mathcal E_7\rangle,\\
\langle\mathcal E_7\rangle
&\le(1+\varepsilon)Nm^2\langle A_8\rangle
+C_{\varepsilon,m}N^2+\langle\mathcal Q_7\rangle.
\end{aligned}
\tag{25}
\]

The lower bound retains the favorable \(\mathcal Q_7\ge0\) by discarding it. Since the known bound on its expectation is \(O(N^3)\), this proves the equivalence

\[
\boxed{
\langle A_8\rangle_\rho=O_{m,I}(N^2)
\quad\Longleftrightarrow\quad
\langle\mathcal T_7-\mathcal B_7\rangle_\rho
\le C_{m,I}N^3.}
\tag{26}
\]

An upper bound on the full nonnegative \(\langle\mathcal T_7\rangle\) of order \(N^3\) is stronger and sufficient. The established separate bounds give only \(\langle\mathcal B_7\rangle,\langle\mathcal T_7\rangle=O(N^5)\), recovering the already known \(\langle A_8\rangle\le\langle R^8\rangle=O(N^4)\). The favorable quartic sign and the full-CAR current control do not estimate the missing kinetic/force correlation.

The fifth-power version likewise has \(\mathcal Q_5\ge0\) and an order-\(N^2\) expectation, while \(\mathcal B_5,\mathcal T_5\) are currently controlled only by order \(N^4\). Any separate finite-matrix bridge from its positive potential response to the corner response requires its own proof; none is silently inserted into this Ward derivation.

## Independent check

Two independent calculations confirmed the exact divergence/Laplacian formulas and the full-CAR current constants, including the seventh-power coefficients and the remainder \(7^7\varepsilon^{-7}m^{-14}N^2\). The current checker obtained an additional independent coefficient check. The parent derivation's author also read this complete note and independently passed all twenty-six equations and the full regularized physical flow, quantum-correction domination, and monotone kinetic limit. A further complete independent review passed all twenty-six equations, including the form-domain and differentiation argument; two additional checks confirmed the regularizer and the actual Gibbs passage. The actual spectral-moment improvement remains unproved, and no existing canonical, status, or journal file was changed.
