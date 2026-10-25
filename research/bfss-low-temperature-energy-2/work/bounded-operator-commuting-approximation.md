# Bounded operator commuting approximation

This note proves a dimension-independent commuting approximation for a fixed number of Hermitian matrices with an operator-norm bound. Optimizing the spectral-bin width at each induction level gives the exponent \(1/(2^d-1)\) for a \(d\)-tuple. Spectral clipping then gives a decomposition of an arbitrary tuple into a commuting part, a common finite-rank tail, and a small Hilbert–Schmidt remainder. The finite-rank tail is retained, with no bound on its operator norm.

The proof below is elementary and complete. It is a new derivation within this research unit, not a claim of priority in the literature. It does not establish a bound on the absolute commuting distance that depends only on the commutator energy for an unbounded tuple.

## Convention

For \(n\times n\) matrices, write

\[
\tau_n(T)=\frac{1}{n}\operatorname{Tr}(T),\qquad
\|T\|_{2,n}^{2}=\tau_n(T^{*}T),\qquad
\delta(A)^{2}=\sum_{1\leq i<j\leq d}\|[A_i,A_j]\|_{2,n}^{2}.
\tag{1}
\]

The tuple length is \(d\); the matrix size \(n\) is arbitrary. Define

\[
\alpha_d=\frac{1}{2^d-1}\quad(d\geq2),\qquad M_2=2,
\tag{2}
\]

and, for \(d\geq3\), set

\[
\begin{split}
B_d&=1+2\sqrt{2(d-2)}(d-1)^{1/4},\\
M_d&=\max\left\{d,\ 1+\sqrt{d-1}+M_{d-1}B_d^{2\alpha_{d-1}}\right\}.
\end{split}
\tag{3}
\]

These constants depend only on \(d\).

## Approximation theorem

Let \(A_1,\ldots,A_d\) be Hermitian contractions. There exist commuting Hermitian contractions \(C_1,\ldots,C_d\) satisfying

\[
\operatorname{Tr}(C_i)=\operatorname{Tr}(A_i),\qquad
\|C_i\|_{2,n}\leq\|A_i\|_{2,n},
\tag{4}
\]

and

\[
\sum_{i=1}^{d}\|A_i-C_i\|_{2,n}^{2}
\leq M_d\delta(A)^{2\alpha_d}.
\tag{5}
\]

In particular, traceless input has traceless commuting output. The construction may be chosen Borel and equivariant under simultaneous unitary conjugation.

### Spectral-bin estimate

Diagonalize a Hermitian matrix \(A_1\), with eigenvalues \(\lambda_a\), for the purpose of computing norms. Fix \(h>0\). For \(\theta\) uniformly distributed on \([0,h)\), let \(P_{\ell}(\theta)\) be the spectral projection of \(A_1\) onto

\[
[\theta+\ell h,\theta+(\ell+1)h),\qquad \ell\in\mathbb Z,
\tag{6}
\]

and put

\[
\mathcal P_{\theta}(T)=\sum_{\ell}P_{\ell}(\theta)TP_{\ell}(\theta).
\tag{7}
\]

Two real numbers \(\lambda_a,\lambda_b\) lie in distinct bins with probability \(\min\{1,|\lambda_a-\lambda_b|/h\}\). Therefore, for every matrix \(T\),

\[
\begin{split}
\mathbb E_{\theta}\|T-\mathcal P_{\theta}(T)\|_{2,n}^{2}
&\leq\frac{1}{nh}\sum_{a,b}|\lambda_a-\lambda_b|\,|T_{ab}|^{2}\\
&\leq\frac{1}{h}\|[A_1,T]\|_{2,n}\|T\|_{2,n}.
\end{split}
\tag{8}
\]

The second inequality is Cauchy–Schwarz on the matrix entries. Applying it to \(A_2,\ldots,A_d\) and using their contraction bounds gives a choice of \(\theta\) for which, with \(B_j=\mathcal P_{\theta}(A_j)\) and \(E_j=A_j-B_j\),

\[
S:=\sum_{j=2}^{d}\|E_j\|_{2,n}^{2}
\leq\frac{\sqrt{d-1}\,\delta(A)}{h}.
\tag{9}
\]

On each nonzero spectral block \(P_{\ell}\), replace \(A_1\) by its scalar block mean:

\[
C_1=\sum_{\ell}\frac{\operatorname{Tr}(P_{\ell}A_1)}{\operatorname{Tr}(P_{\ell})}P_{\ell}.
\tag{10}
\]

Every eigenvalue in a block lies in an interval of length \(h\). Consequently

\[
\|A_1-C_1\|_{2,n}^{2}\leq h^{2}.
\tag{11}
\]

Both pinching and taking a scalar block mean preserve trace, preserve Hermiticity, and contract the operator norm and Hilbert–Schmidt norm. Moreover, \(C_1\) commutes with every block-diagonal matrix for this decomposition.

### Commutator after pinching

For \(2\leq j<k\leq d\), the exact identity

\[
[B_j,B_k]=[A_j,A_k]-[E_j,A_k]-[B_j,E_k]
\tag{12}
\]

and the contraction bounds imply

\[
\|[B_j,B_k]-[A_j,A_k]\|_{2,n}
\leq2\bigl(\|E_j\|_{2,n}+\|E_k\|_{2,n}\bigr).
\tag{13}
\]

Each index \(j\in\{2,\ldots,d\}\) occurs in \(d-2\) unordered pairs. Hence, if

\[
(\delta')^{2}=\sum_{2\leq j<k\leq d}\|[B_j,B_k]\|_{2,n}^{2},
\tag{14}
\]

the triangle inequality for the direct sum of Hilbert–Schmidt spaces gives

\[
\delta'\leq\delta(A)+2\sqrt{2(d-2)S}.
\tag{15}
\]

### Direct-sum induction

First, the assertion holds for every \(d\) when \(\delta(A)=0\), by choosing \(C_i=A_i\). When \(\delta(A)\geq1\), choose \(C_i=\tau_n(A_i)I\). The total squared error is at most \(d\), so (5) holds because \(M_d\geq d\).

For \(d=2\) and \(0<\delta(A)<1\), use (9)–(11) with \(h=\delta(A)^{1/3}\). The matrices \(C_1\) and \(C_2=B_2\) commute, and

\[
\|A_1-C_1\|_{2,n}^{2}+\|A_2-C_2\|_{2,n}^{2}
\leq h^{2}+\frac{\delta(A)}{h}
=2\delta(A)^{2/3}.
\tag{16}
\]

Suppose now that (5) is proved for \(d-1\) matrices, for every matrix size and every nonnegative commutator norm. Let \(n_{\ell}=\operatorname{Tr}(P_{\ell})\), \(p_{\ell}=n_{\ell}/n\), and let \(\delta_{\ell}\) be the commutator norm of the restricted tuple \((B_2|_{P_{\ell}},\ldots,B_d|_{P_{\ell}})\) using the normalized trace on that block. Then

\[
(\delta')^{2}=\sum_{\ell}p_{\ell}\delta_{\ell}^{2}.
\tag{17}
\]

Apply the induction hypothesis inside each block, obtaining commuting matrices \(C_2,\ldots,C_d\) which also commute with \(C_1\). Concavity of \(t\mapsto t^{\alpha_{d-1}}\) gives

\[
\begin{split}
\sum_{j=2}^{d}\|B_j-C_j\|_{2,n}^{2}
&\leq M_{d-1}\sum_{\ell}p_{\ell}\delta_{\ell}^{2\alpha_{d-1}}\\
&\leq M_{d-1}(\delta')^{2\alpha_{d-1}}.
\end{split}
\tag{18}
\]

This step also covers blocks with \(\delta_{\ell}\geq1\), because the induction statement already included that case. Each \(E_j\) is off block diagonal, whereas \(B_j-C_j\) is block diagonal, so they are orthogonal in the Hilbert–Schmidt inner product. It follows that

\[
\sum_{i=1}^{d}\|A_i-C_i\|_{2,n}^{2}
\leq h^{2}+S+M_{d-1}(\delta')^{2\alpha_{d-1}}.
\tag{19}
\]

Write \(\alpha=\alpha_{d-1}\), \(\beta=\alpha/(2+\alpha)=\alpha_d\), and choose \(h=\delta(A)^{\beta}\). Since \(0<\delta(A)<1\), equations (9) and (15) yield

\[
\begin{split}
S&\leq\sqrt{d-1}\,\delta(A)^{1-\beta},\\
\delta'&\leq B_d\delta(A)^{(1-\beta)/2}.
\end{split}
\tag{20}
\]

The exponent identities and inequality needed in (19) are

\[
\alpha(1-\beta)=2\beta,\qquad 1-\beta\geq2\beta.
\tag{21}
\]

Combining (19)–(21) proves (5) with the recurrence (3). Trace preservation and both norm-contraction statements follow through each block restriction and direct sum. This completes the induction.

### Measurable choice

No eigenvector choice is needed in the construction: only spectral projections, block traces, and restrictions occur. For fixed \(h\), the pinching cost in (9) is constant on each complementary interval determined by the finitely many eigenvalue residues modulo \(h\). Order these intervals and select the midpoint of the first interval whose cost does not exceed the bound in (9). Such an interval exists by the averaging argument. Use the same rule recursively in every nonzero block, with the scalar choices already specified for \(\delta\geq1\). The number of induction levels is at most \(d-1\). All tests are Borel and invariant under simultaneous conjugation, establishing the stated Borel equivariant choice.

## Scaling

If \(\|X_i\|_{\mathrm{op}}\leq R\) for all \(i\), with \(R>0\), applying (5) to \(A_i=X_i/R\) and rescaling gives commuting \(C_i\) with the same traces, \(\|C_i\|_{\mathrm{op}}\leq R\), and

\[
\sum_{i=1}^{d}\|X_i-C_i\|_{2,n}^{2}
\leq M_d R^{2}\left(\frac{\sum_{i<j}\|[X_i,X_j]\|_{2,n}^{2}}{R^{4}}\right)^{\alpha_d}.
\tag{22}
\]

For the BFSS convention

\[
w(X)=\frac12\sum_{i=1}^{9}\|X_i\|_{2,n}^{2},\qquad
v(X)=\frac12\sum_{i<j}\|[X_i,X_j]\|_{2,n}^{2},
\tag{23}
\]

equation (22) reads

\[
\sum_{i=1}^{9}\|X_i-C_i\|_{2,n}^{2}
\leq M_9 R^{2}\left(\frac{2v(X)}{R^{4}}\right)^{1/511}.
\tag{24}
\]

The operator-norm hypothesis is essential to the proof of (13). Equation (24) is therefore not a replacement, under the same hypotheses, for the unbounded estimate recorded in [commuting probe reduction](commuting-probe-reduction.md).

## Rank-tail decomposition

Let \(X_1,\ldots,X_d\) be arbitrary Hermitian matrices and \(R>0\). Define the scalar clipping function and associated matrices by

\[
f_R(t)=\max\{-R,\min\{t,R\}\},\qquad
A_i=f_R(X_i),\qquad K_i=X_i-A_i.
\tag{25}
\]

For any Hermitian \(H\), any matrix \(T\), and any scalar \(1\)-Lipschitz function \(f\), calculation in an eigenbasis of \(H\) gives

\[
\|[f(H),T]\|_{2,n}^{2}
=\frac1n\sum_{a,b}|f(\lambda_a)-f(\lambda_b)|^{2}|T_{ab}|^{2}
\leq\|[H,T]\|_{2,n}^{2}.
\tag{26}
\]

Applying (26) once in each variable shows that clipping does not increase any pairwise commutator norm:

\[
\|[A_i,A_j]\|_{2,n}
\leq\|[X_i,A_j]\|_{2,n}
\leq\|[X_i,X_j]\|_{2,n}.
\tag{27}
\]

Let \(W\) be the sum of the spectral subspaces \(\mathbf 1_{\{|X_i|>R\}}\mathbb C^n\). Since \(K_i\) is Hermitian and supported on its corresponding tail subspace, all \(K_i\) have the same two-sided support bound

\[
K_i=P_WK_iP_W,\qquad
\dim(W)\leq\sum_i\operatorname{rank}\mathbf 1_{\{|X_i|>R\}}
\leq\frac{n}{R^{2}}\sum_i\|X_i\|_{2,n}^{2}.
\tag{28}
\]

Apply (22) to the clipped tuple \(A\), and write \(Y_i=A_i-C_i\). Then

\[
X_i=C_i+K_i+Y_i,\qquad [C_i,C_j]=0,
\tag{29}
\]

with

\[
\begin{split}
\|C_i\|_{\mathrm{op}}&\leq R,\qquad
\|C_i\|_{2,n}\leq\|X_i\|_{2,n},\qquad
\|K_i\|_{2,n}\leq\|X_i\|_{2,n},\\
\operatorname{Tr}(Y_i)&=0,\\
\sum_i\|Y_i\|_{2,n}^{2}
&\leq M_dR^{2}\left(\frac{\sum_{i<j}\|[X_i,X_j]\|_{2,n}^{2}}{R^{4}}\right)^{\alpha_d}.
\end{split}
\tag{30}
\]

In the BFSS convention, the dimension bound is \(\dim(W)\leq2nw(X)/R^{2}\) and the final line of (30) has the right hand side of (24). The tail \(K\) is retained exactly; no estimate on its operator norm is asserted. Even for traceless \(X_i\), clipping can produce nonzero trace. Accordingly \(C_i\) and \(K_i\) need not be separately traceless; their traces cancel, while each \(Y_i\) is traceless.

This decomposition avoids replacing the original tuple by a compression to \(W^{\perp}\), which would require estimating new commutator terms. It does not show that the entire noncommuting residual \(K+Y\) has bounded Hilbert–Schmidt norm independent of \(w(X)\).

## Source and scope

Bansil and Kachkovskiy, [*On almost commuting matrices with respect to the normalized Hilbert–Schmidt norm*](https://arxiv.org/html/2608.31000), Theorem 1.1, prove the pair exponent \(1/3\) with an approximant commuting with the first input. Their Theorem 1.3 treats one matrix against a finite tuple, and Corollary 1.4 records the iterated exponent \(1/3^{d-1}\) for the Hilbert–Schmidt distance. Their sharpness statement concerns the additional first-input commutation constraint. It does not rule out an unrestricted square-root estimate.

The improvement proved here comes from retaining \(h\) as a free parameter in (19), then choosing it using the exponent of the remaining \((d-1)\)-tuple problem. The resulting recurrence is \(\alpha_d=\alpha_{d-1}/(2+\alpha_{d-1})\), rather than dividing the preceding exponent by \(3\). Neither an unrestricted square-root estimate for arbitrary tuples nor an absolute unbounded Hilbert–Schmidt residual is established here.
