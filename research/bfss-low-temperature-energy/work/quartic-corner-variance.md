# Quartic corner variance

The complete corner potential has a finite-rank expansion whose leading fluctuation is a matrix-valued dilation response. The remainder has a Haar second moment controlled by the eighth radial moment. On the actual original singlet Gibbs state this proves an \(O_{k,m,I}(N^3)\) variance bound. Given the established radial moments, the proposed \(O_k(N^2)\) bound is equivalent to a specific additional original-Gibbs response estimate; it does not follow from a bound on \(\langle V^2\rangle\) alone.

Lacia read the full [entry](../ENTRY.md), [problem](../input/problem.md), [task](../msg/quartic-corner-variance-task18.md), [corner coupling flow](corner-coupling-flow.md), and the relevant force and heat statements in the [potential instrument](quartic-potential-instrument.md). This note only introduces new research material. It does not change the completed global potential-pin scope or assert potential-pin transport.

This canonical source preserves every mathematical block from the frozen [derivation](../msg/quartic-corner-variance-derivation18.md). The [safe original-Gibbs moment theorem](../msg/quartic-corner-moment18.md) and its [complete review](../msg/quartic-corner-moment-review18.md) provide additional scalar moments. The separate [physical spike obstruction](../msg/quartic-corner-spike18.md), with its [independent review](../msg/quartic-corner-spike-check18.md), shows why the stated scalar moment scales do not close the stronger tensor correlation for arbitrary physical singlets. None of these statements identifies that family with the actual Gibbs state.

## Normalization

Let \(N>n=N-k\ge2\), let \(P\) be a Haar rank-\(n\) projector, and put \(Q=1-P\). Set
\[
R^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,\qquad
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad
V_A(P)=\frac N4\sum_{I,J}\|[PX_IP,PX_JP]\|_{\rm HS}^2.
\tag{1}
\]
Removing the scalar part of each compression leaves its commutator unchanged, so (1) is the requested traceless-corner observable. Put \(x=n/N\) and \(\alpha=(n^2-1)/(N^2-1)\). The undilated rank-\(n\) potential is \(xV_A\), while the canonical dilation by \(x^{-1/2}\) multiplies it by \(x^{-2}\). Thus the dilated potential is \(x^{-1}V_A\). The exact corner flow therefore gives
\[
\mathbb E_P V_A
=\alpha x\,[xV+(1-x)W_N],
\qquad
W_N=\frac{N^2G_N-4V}{2(N^2-4)}.
\tag{2}
\]
This also follows directly from the checked undilated coefficients \(a_{N,n},b_{N,n}\): \(\mathbb EV_A=a_{N,n}V+(N/4)b_{N,n}G_N\). Since \(N\ge3\), the denominator in (2) is nonzero. The Gram term is retained throughout.

## Response expansion

Define the Hermitian force and response matrices
\[
F_I=\nabla_I V=N\sum_J[X_J,[X_J,X_I]],
\qquad
K=\frac12\sum_I\{X_I,F_I\},
\qquad
K_0=K-\frac{4V}{N}1.
\tag{3}
\]
Here \(F_I\) is the bosonic force, not the scalar Yukawa observable. Euler homogeneity gives
\[
\operatorname{Tr}K=\sum_I\operatorname{Tr}X_IF_I=4V,
\qquad
\operatorname{Tr}K_0^2=\operatorname{Tr}K^2-\frac{16V^2}{N}\ge0.
\tag{4}
\]
There is an exact expansion
\[
\boxed{\quad V_A(P)=V-\operatorname{Tr}(QK)+\mathcal E_Q.\quad}
\tag{5}
\]
To see this without a differential approximation, write
\[
V_A(P)=\frac N2\sum_{I,J}\operatorname{Tr}
\bigl(PX_IPX_IPX_JPX_J-PX_IPX_JPX_IPX_J\bigr)
\tag{6}
\]
and replace each of the four projectors by \(1-Q\). The zero-\(Q\) terms give \(V\). Cyclicity of the trace and interchange of \(I,J\) identify the one-\(Q\) coefficient as
\[
K=N\sum_{I,J}
\bigl(X_I^2X_J^2+X_IX_J^2X_I-2X_IX_JX_IX_J\bigr),
\tag{7}
\]
which is exactly (3). The remainder \(\mathcal E_Q\) consists of the terms containing two, three, or four occurrences of \(Q\). Formula (7) is Hermitian after the indicated sum even though its individual words need not be Hermitian.

The useful estimate is
\[
\boxed{\quad
\|\mathcal E_Q\|_{L^2(P)}
\le C k^2\frac{R^4}{N},
\quad C=6c^2+4c^3+c^4,
\quad c=2(8!)^{1/8}.
\quad}
\tag{8}
\]
No operator-norm regularity, no suppression of a low-rank spike, and no noncommutativity assumption enters this estimate.

## Remainder proof

Write \(Q=\sum_{a=1}^k u_au_a^*\), where the \(u_a\) are Haar orthonormal columns in \(\mathbb C^N\). For every even \(p\le8\), every traceless Hermitian \(X\), and every pair of column indices,
\[
\|u_a^*Xu_b\|_{L^p}\le
2(p!)^{1/p}\frac{\|X\|_{\rm HS}}{N}.
\tag{9}
\]
For a diagonal entry, the uniform-vector moment identity gives
\[
\mathbb E(u^*Xu)^p
=\frac1{N(N+1)\cdots(N+p-1)}
\sum_{\pi\in S_p}\prod_{C\in\mathrm{Cycle}(\pi)}
\operatorname{Tr}X^{|C|}.
\tag{10}
\]
All permutations with a one-cycle vanish. For every remaining cycle, \(|\operatorname{Tr}X^\ell|\le\|X\|_{\rm HS}^{\ell}\), since \(\ell\ge2\). This proves (9), even with the prefactor 1 in place of 2, when \(a=b\). For \(a\ne b\), complex polarization expresses \(u_a^*Xu_b\) as four quadratic forms of the uniform unit vectors \((u_a+i^r u_b)/\sqrt2\), with coefficients of absolute value \(1/2\). Minkowski proves the factor 2. Haar columns under \(U(N)\) can be used here because the projector distribution is identical to that from \(SU(N)\).

For an arbitrary matrix \(Y\), a singular-value decomposition, Minkowski, and Cauchy–Schwarz give
\[
\|u_a^*Yu_b\|_{L^p}
\le(p!)^{1/p}\frac{\|Y\|_1}{N}.
\tag{11}
\]
Indeed each rank-one singular-value summand is bounded by the product of two \(L^{2p}\) scalar overlaps, and a uniform complex unit vector obeys \(\mathbb E|u^*v|^{2p}=p!/\bigl(N(N+1)\cdots(N+p-1)\bigr)\) for unit \(v\). No independence of columns is used. If \(Y\) is a word containing at least two of the \(X_I\), Schatten Hölder and \(\|X_I\|_{\rm op}\le\|X_I\|_{\rm HS}\) imply
\[
\|Y\|_1\le\prod_{X_I\text{ in }Y}\|X_I\|_{\rm HS}.
\tag{12}
\]

A trace word containing \(s\) occurrences of \(Q\), with \(2\le s\le4\), is a sum of \(k^s\) products of \(s\) matrix entries. The intervening blocks have positive lengths whose sum is four. Apply (9) to a one-letter block and (11)–(12) to every longer block, followed by Hölder with exponent \(2s\). Its \(L^2\) norm is at most
\[
\left(\frac{ck}{N}\right)^s
\prod_{X_I\text{ in the word}}\|X_I\|_{\rm HS}.
\tag{13}
\]
There are \(\binom4s\) such terms for each of the two words in (6). Summing over \(I,J\) gives \(\sum_{I,J}\|X_I\|_{\rm HS}^2\|X_J\|_{\rm HS}^2=R^4\). Consequently
\[
\|\mathcal E_Q\|_2
\le NR^4\sum_{s=2}^4\binom4s\left(\frac{ck}{N}\right)^s
\le Ck^2\frac{R^4}{N},
\tag{14}
\]
where the last step only uses \(k/N\le1\). This proves (8).

## Variance reduction

The second moment of a Haar rank-\(k\) projector is
\[
\operatorname{Var}_Q\operatorname{Tr}(QK)
=\frac{k(N-k)}{N(N^2-1)}
\left(\operatorname{Tr}K^2-\frac{(\operatorname{Tr}K)^2}{N}\right)
=a_{N,k}\operatorname{Tr}K_0^2,
\quad a_{N,k}=\frac{kn}{N(N^2-1)}.
\tag{15}
\]
For example, invariance writes \(\mathbb E(Q\otimes Q)\) as a linear combination of the identity and flip. The relations \(\operatorname{Tr}Q=k\) and \(\operatorname{Tr}Q^2=k\) fix the flip coefficient to \(a_{N,k}\), giving (15).

Center (5) in Haar measure. The triangle and reverse triangle inequalities, with \(\|\mathcal E_Q-\mathbb E\mathcal E_Q\|_2\le\|\mathcal E_Q\|_2\), prove the pointwise two-sided estimate
\[
\boxed{\quad
\left|\sqrt{\mathcal V_V(X)}
-\sqrt{a_{N,k}\operatorname{Tr}K_0(X)^2}\right|
\le Ck^2\frac{R(X)^4}{N}.
\quad}
\tag{16}
\]
In particular
\[
\mathcal V_V(X)
\le2a_{N,k}\operatorname{Tr}K_0(X)^2
+2C^2k^4\frac{R(X)^8}{N^2}.
\tag{17}
\]
These formulas retain the complete scalar potential, including configurations that commute before compression.

For any probability law \(\nu\) of \(X\) with finite displayed moments, apply the same triangle inequalities in the joint law \(\nu(dX)dP\), keeping the centering conditional on \(X\). This yields
\[
\left|\sqrt{\langle\mathcal V_V\rangle_\nu}
-\sqrt{a_{N,k}\langle\operatorname{Tr}K_0^2\rangle_\nu}\right|
\le\frac{Ck^2}{N}\sqrt{\langle R^8\rangle_\nu}.
\tag{18}
\]
Invariance of \(\nu\) is unnecessary for (18).

## Original Gibbs bound

Fix \(m>0\) and \(\beta\) in a compact positive interval. The physical bounds used in the potential instrument are
\[
H\ge\frac{Nm^2}{2}R^2\ge0,
\qquad H\ge T+V+\frac{Nm^2}{4}R^2-C_N,
\qquad C_N=32(N^2-1)/m^2.
\tag{19}
\]
They are form bounds on the full prescribed singlet space. The original-Gibbs spectral tail also gives, for each fixed positive integer \(j\),
\[
\langle(H+1)^j\rangle_\rho=O_{j,m,I}(N^{2j}).
\tag{20}
\]
This follows by integrating \(j u^{j-1}\min\{1,\exp(A-\beta u/2)\}\), with \(A=\log Z(\beta/2)-\log Z(\beta)=O(N^2)\). The heat estimate is used on the enlarged inverse-temperature band down to \(\beta_-/2\).

Here are complete radial multiplier steps sufficient for (18). For a normalized physical eigenvector \(H\psi=E\psi\), write \(\mu_j=\langle R^{2j}\rangle_\psi\). Start from \(\mu_0=1\) and \(\mu_1\le2E/(Nm^2)\). Inductively suppose \(\mu_j,\mu_{j-1}<\infty\), and use the bounded Lipschitz multiplier \(f_L=\min\{R^j,L\}\). Its gradient is globally bounded for each fixed \(L\); scalar gauge invariance preserves physical support. The scalar IMS identity gives
\[
q_H[f_L\psi]
=E\|f_L\psi\|^2+\frac1{2N}\int|\nabla f_L|^2|\psi|^2.
\tag{21}
\]
It is justified by smooth bounded radial approximants in the separated form norm. To remove the cutoff, apply the same identity to \(f_L-f_M\). Its squared gradient is bounded by \(j^2R^{2j-2}\) on a radial tail, and its squared value is bounded by \(R^{2j}\) on that tail. Dominated convergence using the two induction hypotheses makes \(f_L\psi\) Cauchy in the nonnegative \(H\)-form norm. Therefore \(R^j\psi\in\mathcal Q(H)\), and
\[
q_H[R^j\psi]=E\mu_j+\frac{j^2}{2N}\mu_{j-1},
\qquad
\mu_{j+1}\le\frac{2E}{Nm^2}\mu_j
+\frac{j^2}{N^2m^2}\mu_{j-1}.
\tag{22}
\]
It follows by induction that \(\mu_j\le C_{j,m}(E+1)^j/N^j\). Gibbs averaging with (20), using Tonelli, proves
\[
\langle R^{2j}\rangle_\rho=O_{j,m,I}(N^j),
\qquad\text{in particular}\qquad
\langle R^8\rangle_\rho=O_{m,I}(N^4).
\tag{23}
\]
No operator-square inequality was used.

The second form bound in (19), applied to \(R^j\psi\), also gives
\[
\langle R^{2j}V\rangle_\psi
\le(E+C_N)\mu_j+\frac{j^2}{2N}\mu_{j-1}.
\tag{24}
\]
At \(j=2\), (20)–(23) imply \(\langle R^4V\rangle_\rho=O(N^4)\). Finally,
\[
\operatorname{Tr}K_0^2\le\operatorname{Tr}K^2
\le R^2\sum_I\|F_I\|_{\rm HS}^2
\le16NR^4V.
\tag{25}
\]
The first nontrivial step is \(\|\{X,F\}/2\|_{\rm HS}\le\|X\|_{\rm op}\|F\|_{\rm HS}\), followed by Cauchy–Schwarz in \(I\); the final step is the checked force inequality. Thus
\[
\boxed{\quad
\langle\operatorname{Tr}K_0^2\rangle_\rho=O_{m,I}(N^5),
\qquad
\langle\mathcal V_V\rangle_\rho=O_{k,m,I}(N^3).
\quad}
\tag{26}
\]
This is an estimate on the actual original Gibbs state, not a claim that an arbitrary invariant configuration law is thermal.

## Remaining correlation

For every fixed \(k\ge1\), \(a_{N,k}\asymp_k N^{-2}\). Therefore (18) and (23) give the equivalence
\[
\boxed{\quad
\langle\mathcal V_V\rangle_\rho=O_{k,m,I}(N^2)
\quad\Longleftrightarrow\quad
\left\langle\operatorname{Tr}
\left(\frac12\sum_I\{X_I,\nabla_IV\}
-\frac{4V}{N}1\right)^2\right\rangle_\rho
=O_{m,I}(N^4).
\quad}
\tag{27}
\]
The response matrix has a factor \(N\) through \(\nabla V\). Taking only its trace loses the information needed in (27). In particular, a raw potential-square estimate \(\langle V^2\rangle=O(N^4)\) controls only the scalar subtraction \(16\langle V^2\rangle/N=O(N^3)\); it does not bound \(\langle\operatorname{Tr}K^2\rangle\). The force and radial arguments above control this latter quantity only by \(O(N^5)\).

No model-specific proof of the additional correlation in (27) is supplied here. A precise candidate probe is the family of color deformation fields
\[
Y_A(X)_I=\frac12\{A,X_I\}-\frac{\operatorname{Tr}(AX_I)}N1,
\qquad \operatorname{Tr}A=0,
\qquad Y_AV=\operatorname{Tr}(AK_0).
\tag{28}
\]
Summing the square over an orthonormal traceless Hermitian basis \(A\) recovers exactly \(\operatorname{Tr}K_0^2\). This identifies the response that a matrix-valued quantum virial estimate would have to control. A fixed \(A\) field is not gauge equivariant and its induced unitary generally does not preserve physical singlet support, so ordinary physical Gibbs variational stationarity cannot simply be applied. Gauge averaging a density matrix does not project it to singlets. An invariant summed identity would need an explicit common domain and its kinetic, fermionic, and charged-intermediate contribution before it could improve (26). No such identity is assumed here.

The exact corner mean in (2) also continues to require Gram-label accounting in any later pin construction. Neither the scalar variance estimate nor the response equivalence alone provides the missing charged-corner domain and label-center argument.

## Check

The [independent Poincaré calculation and review](quartic-corner-variance-review.md) checks the response expansion, Haar remainder, radial domain argument, and variance equivalence. A separate numerical algebra check used three random traceless Hermitian \(6\times6\) matrices and deletion \(k=2\): the two response formulas agreed to \(1.7\times10^{-12}\) in Hilbert–Schmidt norm, Euler homogeneity agreed to displayed precision, and the directional derivative of the four-projector polynomial agreed with \(-\operatorname{Tr}(QK)\) to relative error \(4.2\times10^{-10}\). These numerical checks supplement the exact derivations; the random script was run with \(\texttt{uv run --with numpy python}\).
