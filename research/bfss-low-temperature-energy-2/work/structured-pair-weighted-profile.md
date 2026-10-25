# Structured pair weighted profile

Two families with curvature of rank at most two satisfy the proposed entropy-versus-Mehler estimate uniformly in the color dimension and in every amplitude. The truncated shift admits a commuting cyclic completion whose error has rank two in each active component. The Hilbert–Cauchy pair admits a commuting repair whose error has a logarithmic singular-value profile controlled by an elementary low-rank approximation. In both families the actual affine Mehler penalty absorbs the remaining amplitude dependence; the frozen vacuum floor is not needed.

These are positive exact test families. They do not prove the corresponding repair statement for an arbitrary pair or for a general nine-tuple. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The penalty convention is that of [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md), also used in [SU(2) Mehler profile](su2-mehler-profile.md). These deductions have not undergone independent review.

## Convention

Work on traceless Hermitian \(n\times n\) matrices with the unnormalized Hilbert–Schmidt inner product and real bracket

\[
[X,Y]_R=-i[X,Y].
\tag{1}
\]

All tuples have nine components; components not displayed below are zero. For a matrix \(T\), define

\[
\nu_t(T)=\#\{j:s_j(T)\ge t\},\qquad
J_\sigma(T)=\sum_{s\ge0}\nu_{2^s\sigma}(T),\qquad
J_\sigma(Y)=\sum_{I=1}^9J_\sigma(Y_I).
\tag{2}
\]

Here \(\sigma>0\) is a fixed singular-value threshold; it is independent of the inverse heat time \(\tau\ge\tau_0>0\). The application may take \(\sigma=1/8\). For \(t\ge0\), write

\[
\theta_\sigma(t)=\#\{s\ge0:2^s\sigma\le t\}
=\begin{cases}
0,&0\le t<\sigma,\\
1+\lfloor\log_2(t/\sigma)\rfloor,&t\ge\sigma.
\end{cases}
\tag{3}
\]

Fix \(L\ge0\), and let

\[
\begin{aligned}
(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R,\qquad I<J,\\
H_B&=\mathcal L_B^*\mathcal L_B,\\
f_\tau(t)&=\sqrt t\tanh(\tau\sqrt t/2),\\
\mathcal P_{\tau,L}(B)
&=\inf_{\max_I\|Y_I\|_{\rm op}\le L}
\langle B/2+Y,f_\tau(H_B)(B/2+Y)\rangle.
\end{aligned}
\tag{4}
\]

The infimum in (4) allows all nine traceless Hermitian fluctuations. A commuting repair means a traceless Hermitian tuple \(C\) with \([C_I,C_J]=0\) for every pair. For each of the two families below, there is such a \(C\) satisfying

\[
\boxed{
nJ_\sigma(B-C)
\le K_{\sigma,L,\tau_0}n^2
+K_{\sigma,L,\tau_0}\frac n2\mathcal P_{\tau,L}(B),
\qquad \tau\ge\tau_0.}
\tag{5}
\]

The constant is independent of \(n\), every amplitude, and \(\tau\ge\tau_0\). Since the ordinary frozen vacuum floor \(E_{\rm vac}(B)\) is nonnegative in the normalization of [low-rank curvature frequency](low-rank-curvature-frequency.md), (5) also proves the candidate bound with \(\tau E_{\rm vac}(B)+(n/2)\mathcal P_{\tau,L}(B)\) on the right for these families.

## Penalty lower bound

If \(0\le H\le M^2\) and \(M>0\), then

\[
f_\tau(H)\succeq
\frac{\tanh(\tau M/2)}M H.
\tag{6}
\]

Indeed, \(u\mapsto\tanh(u)/u\) decreases on \((0,\infty)\), as follows from concavity of \(\tanh\) and its value zero at the origin. Scalar functional calculus gives (6). Also

\[
\mathcal L_B(B/2+Y)_{IJ}
=[B_I,B_J]_R+[B_I,Y_J]_R+[Y_I,B_J]_R.
\tag{7}
\]

If only \(B_1,B_2\) are nonzero, then

\[
\|\mathcal L_B\|
\le2\sqrt{\|B_1\|_{\rm op}^2+\|B_2\|_{\rm op}^2}.
\tag{8}
\]

To see (8), set \(A_j=\operatorname{ad}_R(B_j)\). The map on \((Y_1,Y_2)\) is \((-A_2,A_1)\), of squared norm at most \(\|A_1\|^2+\|A_2\|^2\). Each of the other seven components contributes the map \(Y_I\mapsto(A_1Y_I,A_2Y_I)\), with the same bound, into mutually orthogonal output components. Finally \(\|A_j\|\le2\|B_j\|_{\rm op}\).

Combining (6) and (7), retaining only the output \(12\), and using \(\|T\|_{\rm HS}\ge\|T\|_{\rm op}\), gives

\[
\mathcal P_{\tau,L}(B)
\ge\frac{\tanh(\tau M/2)}M
\left[
\|[B_1,B_2]_R\|_{\rm op}
-2L\bigl(\|B_1\|_{\rm op}+\|B_2\|_{\rm op}\bigr)
\right]_+^2
\tag{9}
\]

whenever \(M\ge\|\mathcal L_B\|\). The bound holds for every allowed nine-component \(Y\) before taking the infimum, so the unused fluctuations do not weaken it.

## Truncated shift

Let \(n\ge2\), let \(S_n\) have ones immediately above the diagonal, and take \(a\ge0\). Set

\[
B_1=\frac a{\sqrt2}(S_n+S_n^\dagger),\qquad
B_2=-\frac{ia}{\sqrt2}(S_n-S_n^\dagger).
\tag{10}
\]

The pair is traceless and satisfies

\[
[B_1,B_2]_R=a^2(P_1-P_n),\qquad
\|B_j\|_{\rm op}\le\sqrt2a.
\tag{11}
\]

Complete the shift in the same color dimension:

\[
U_n=S_n+e_ne_1^*,\qquad
C_1=\frac a{\sqrt2}(U_n+U_n^*),\qquad
C_2=-\frac{ia}{\sqrt2}(U_n-U_n^*).
\tag{12}
\]

The matrix \(U_n\) is unitary with zero trace. Consequently its Hermitian real and imaginary parts commute, and \(C\) is a commuting traceless repair. Each of \(B_1-C_1\) and \(B_2-C_2\) has precisely two nonzero singular values, both equal to \(a/\sqrt2\), unless \(a=0\), when the error is zero. Thus

\[
\boxed{J_\sigma(B-C)=4\theta_\sigma(a/\sqrt2).}
\tag{13}
\]

There is no factor of \(n\) in this profile. Taking \(M=4a\) in (9) gives, for \(a>0\),

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge\frac a4\tanh(2\tau a)
\bigl(a-4\sqrt2L\bigr)_+^2.}
\tag{14}
\]

The same lower bound is zero and valid at \(a=0\). Define \(a_0=\max\{1,8\sqrt2L\}\). For \(a\ge a_0\),

\[
\mathcal P_{\tau,L}(B)
\ge\frac{a^3}{16}\tanh(2\tau_0).
\tag{15}
\]

Since \(\theta_\sigma(a/\sqrt2)\le K_\sigma(1+\log a)\le K_\sigma a^3\) for \(a\ge1\), (15) absorbs (13). For \(a<a_0\), (13) is bounded by a constant depending only on \(\sigma,L\). Therefore this family satisfies the stronger estimate

\[
nJ_\sigma(B-C)
\le K_{\sigma,L,\tau_0}n
+K_{\sigma,L,\tau_0}\frac n2\mathcal P_{\tau,L}(B).
\tag{16}
\]

The \(n=1\) traceless shift tuple is zero and can be repaired by \(C=0\).

## Hilbert–Cauchy approximation

For \(m\ge1\), let

\[
H_m=\left(\frac1{i+j}\right)_{i,j=1}^m.
\tag{17}
\]

This matrix is positive semidefinite, since \(1/(i+j)=\int_0^1t^{i-1/2}t^{j-1/2}\,dt\). Its operator norm has the uniform bound

\[
\|H_m\|_{\rm op}\le\pi.
\tag{18}
\]

Here is a direct weighted Schur proof. Put \(w_i=i^{-1/2}\). The function \(t\mapsto((i+t)\sqrt t)^{-1}\) decreases, so

\[
\sum_{j=1}^m\frac{w_j}{i+j}
\le\int_0^\infty\frac{dt}{(i+t)\sqrt t}
=\pi w_i.
\tag{19}
\]

For every vector \(x\), the inequality \(2|x_i||x_j|\le (w_j/w_i)|x_i|^2+(w_i/w_j)|x_j|^2\), followed by symmetry and (19), yields \(\sum_{ij}(H_m)_{ij}|x_i||x_j|\le\pi\|x\|_2^2\), proving (18).

Partition the row index into

\[
I_k=\{i:2^k\le i<2^{k+1},\ i\le m\},\qquad
0\le k\le\lfloor\log_2m\rfloor,
\qquad K_m=1+\lfloor\log_2m\rfloor.
\tag{20}
\]

For \(i\in I_k\), put \(c_k=3\cdot2^{k-1}\). Then

\[
q_{ij}=\frac{i-c_k}{c_k+j},\qquad |q_{ij}|\le\frac13.
\tag{21}
\]

For every integer \(p\ge0\), the exact finite geometric expansion is

\[
\frac1{i+j}
=\sum_{r=0}^{p-1}\frac{(-1)^r(i-c_k)^r}{(c_k+j)^{r+1}}
+\frac{(-q_{ij})^p}{i+j}.
\tag{22}
\]

For each \(k,r\), the corresponding first term is a rank-one matrix with row support in \(I_k\). Thus (22) gives an approximation \(R_p\) satisfying

\[
\operatorname{rank}R_p\le pK_m,\qquad
|(H_m-R_p)_{ij}|\le3^{-p}(H_m)_{ij},\qquad
\|H_m-R_p\|_{\rm op}\le\pi3^{-p}.
\tag{23}
\]

The last inequality follows from the componentwise estimate \(|(H_m-R_p)x|\le3^{-p}H_m|x|\) and (18); no symmetry of \(R_p\) is required.

For \(0<t\le\pi\), take \(p=1+\lfloor\log_3(\pi/t)\rfloor\), so \(\pi3^{-p}<t\). The singular-value minimax principle and (23) imply

\[
\nu_t(H_m)
\le\min\left\{m,
K_m\left[1+\frac{\log(\pi/t)}{\log3}\right]\right\},
\qquad \nu_t(H_m)=0\quad(t>\pi).
\tag{24}
\]

For \(b>0\), only \(s\le\log_2(\pi b/\sigma)\) can contribute to \(J_\sigma(bH_m)\). Substituting \(t=2^s\sigma/b\) into (24) and summing the resulting arithmetic progression proves

\[
\boxed{
J_\sigma(bH_m)
\le K_\sigma\log(em)(1+\log_+b)^2
\le K_\sigma(m+b).}
\tag{25}
\]

The bound also holds at \(b=0\), with zero profile and \(\log_+0=0\). For the second inequality, use \(\log(em)\le K\sqrt m\) and \((1+\log_+b)^2\le K\sqrt{\max\{1,b\}}\), followed by the arithmetic–geometric mean inequality and \(m\ge1\). All constants in (18)–(25) are independent of \(m\); only the profile constants in (25) depend on the fixed threshold \(\sigma\).

## Hilbert–Cauchy pair

Let \(n=2m\), \(a,b\ge0\), and define

\[
\begin{aligned}
B_1&=a\,\operatorname{diag}(1,2,\ldots,m,-1,-2,\ldots,-m),\\
B_2&=b\begin{pmatrix}0&H_m\\H_m&0\end{pmatrix},
\qquad X=am.
\end{aligned}
\tag{26}
\]

Both matrices are already traceless, so no scalar centering is necessary. If \(\mathbf J_m\) denotes the all-ones matrix, then

\[
[B_1,B_2]_R
=-iab\begin{pmatrix}0&\mathbf J_m\\-\mathbf J_m&0\end{pmatrix},
\qquad
\|[B_1,B_2]_R\|_{\rm op}=Xb.
\tag{27}
\]

The curvature has rank two when \(ab>0\). Also \(\|B_1\|_{\rm op}=X\) and \(\|B_2\|_{\rm op}\le\pi b\). For the commuting repair \(C=(B_1,0,\ldots,0)\), a fixed block unitary diagonalizes \(B_2\) to \(\operatorname{diag}(bH_m,-bH_m)\). Therefore (25) yields

\[
\boxed{
J_\sigma(B-C)=2J_\sigma(bH_m)
\le K_\sigma\log(em)(1+\log_+b)^2
\le K_\sigma(m+b).}
\tag{28}
\]

For \(X+\pi b>0\), choose \(M=2(X+\pi b)\) in (9) to obtain the actual penalty estimate

\[
\boxed{
\mathcal P_{\tau,L}(B)
\ge\frac{\tanh[\tau(X+\pi b)]}{2(X+\pi b)}
\bigl[Xb-2L(X+\pi b)\bigr]_+^2.}
\tag{29}
\]

The zero tuple has zero profile and needs no estimate involving this denominator. Put

\[
\Lambda=\max\{1,L\},\qquad X_0=8\pi\Lambda,\qquad b_0=8\Lambda.
\tag{30}
\]

If \(X\ge X_0\) and \(b\ge b_0\), the bracket in (29) is at least \(Xb/2\). Hence

\[
\begin{aligned}
\mathcal P_{\tau,L}(B)
&\ge\frac{\tanh[\tau(X+\pi b)]X^2b^2}{8(X+\pi b)}\\
&\ge c_{L,\tau_0}b,\\
c_{L,\tau_0}
&=4\pi\Lambda^2\tanh(16\pi\tau_0\Lambda)>0.
\end{aligned}
\tag{31}
\]

For the last step, \(X^2b/(X+\pi b)\) increases separately in \(X\) and \(b\): its reciprocal is \(1/(Xb)+\pi/X^2\). Evaluate it and the hyperbolic tangent at \((X_0,b_0,\tau_0)\).

Choose the repair for all amplitudes as follows:

* If \(X<X_0\), take \(C=(0,B_2,0,\ldots,0)\). The sole error \(B_1\) has operator norm below \(X_0\), so \(J_\sigma(B-C)\le n\theta_\sigma(X_0)\).
* If \(X\ge X_0\) and \(b<b_0\), take \(C=(B_1,0,\ldots,0)\). The sole error \(B_2\) has operator norm below \(\pi b_0=X_0\), giving the same profile bound.
* If \(X\ge X_0\) and \(b\ge b_0\), take \(C=(B_1,0,\ldots,0)\). Equations (28) and (31), with \(m=n/2\), give

    \[
    nJ_\sigma(B-C)
    \le K_\sigma n^2+\frac{K_\sigma}{c_{L,\tau_0}}n\mathcal P_{\tau,L}(B).
    \tag{32}
    \]

Every displayed repair is commuting and traceless. The three cases prove (5) for all \(a,b\ge0\), including the degenerate commuting pairs. The estimate uses the distribution of singular values in (25), while a uniform bound based only on the full rank and the operator norm of \(B_2\) would retain an unnecessary factor of \(m\) in the amplitude-dependent term. Extending this mechanism beyond the two structured families remains open.
