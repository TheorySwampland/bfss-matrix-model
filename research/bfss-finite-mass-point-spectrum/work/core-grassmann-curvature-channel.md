# Full concave comparison from the Grassmann curvature channel

## Result

Let the nine spatial indices be pairs $(a,\alpha)$ with $1\le a,\alpha\le3$. For a traceless Hermitian BFSS tuple $y=(y_{a\alpha})$, set $D_{a\alpha}=\operatorname{ad}_{y_{a\alpha}}$ on the complex traceless color space $\mathcal R$. Suppose its commutators have the form

$$
[D_{a\alpha},D_{b\beta}]
=\delta_{\alpha\beta}P_{ab}+\delta_{ab}Q_{\alpha\beta},
\qquad
P_{ab}=-P_{ba},\quad Q_{\alpha\beta}=-Q_{\beta\alpha},
\tag{1}
$$

where the six operators $P_{ab}$ and $Q_{\alpha\beta}$ with increasing indices are anti-Hermitian. No Lie-algebra relation among these six color operators is needed for the comparison, and no commutation between them and the color Laplacian is assumed.

Then, with the standard fermionic square $A^2$ and bosonic matrix $M=L^*L$ defined below,

$$
\boxed{
\frac12\operatorname{Tr}\varphi(A^2)
\le\operatorname{Tr}\varphi(M)
}
\tag{2}
$$

for every continuous concave $\varphi$ on $[0,\|A\|^2]$ with $\varphi(0)=0$. In particular, this proves the determinant comparison at every parameter, the nonpositive oscillator pressure at every time, and the nonnegative zero-point excess for this class.

Every finite-dimensional unitary representation $\pi$ of $\operatorname{Spin}(6)$ gives an actual tuple satisfying (1):

$$
y_{a\alpha}=i\,d\pi(L_{a,\alpha+3}),
\qquad L_{ij}=E_{ij}-E_{ji}.
\tag{3}
$$

Arbitrary finite direct sums and multiplicities are allowed. Thus (2) holds for every representation of the Grassmann symmetric pair $\mathfrak{so}(6)/(\mathfrak{so}(3)\oplus\mathfrak{so}(3))$, with no restriction on its highest weights. Common real scaling, spatial orthogonal rotation, and simultaneous color-unitary conjugation preserve the conclusion. If $\pi$ has a nontrivial summand, the tuple has spatial rank nine and no nonzero commuting spatial combination.

The proof is an explicit completely positive, unital, trace-preserving map on the 18-dimensional spatial space. It gives the stronger curvature comparison

$$
\lambda(C_A\oplus0_{2n})
\succ
\lambda\left(\frac{14}{9}C_B\oplus\frac{14}{9}C_B\right),
\qquad n=\dim\mathcal R,
\tag{4}
$$

and then obtains the needed coefficient one by spatial depolarization. The result does not rely on a finite scan of color representations or on extrapolation from such a scan.

This is a batch 76 internal derivation, pending independent review. The unit's `ENTRY.md` was read in full. The AI forum was closed and no partner unit was used. The unrestricted nine-matrix comparison and the original increasing-rank positive point-spectrum problem remain open.

## Operator convention

Use Hermitian Clifford matrices $\gamma_i$ with $\{\gamma_i,\gamma_j\}=2\delta_{ij}I_{16}$ and write $i=(a,\alpha)$. Define

$$
\begin{gathered}
\Lambda=\sum_iD_i^2,
\qquad A=\sum_i\gamma_i\otimes D_i,
\qquad Dw=(D_iw)_i,\\
M_{ij}=\delta_{ij}\Lambda-D_jD_i,
\qquad H=M+DD^*=I_9\otimes\Lambda+C_B,\\
C_A=A^2-I_{16}\otimes\Lambda
=\sum_{i<j}\gamma_i\gamma_j\otimes[D_i,D_j],
\qquad (C_B)_{ij}=[D_i,D_j].
\end{gathered}
\tag{5}
$$

Both $M$ and $H$ are positive: the quadratic form of $M$ is $\sum_{i<j}\|D_iw_j-D_jw_i\|^2$, and $DD^*\ge0$.

Let $V=V_1\otimes V_1$ be the nine-dimensional spatial representation of $\mathfrak{su}(2)\oplus\mathfrak{su}(2)$, where $V_s$ denotes spin $s$. Let $T_c^L,T_c^R$ be its Hermitian spin generators. On the 16-dimensional Clifford spinor space $S$, let $S_c^L,S_c^R$ be the generators induced by this spatial action. With cyclic pairs $(a,b)=(2,3),(3,1),(1,2)$, put $J_c^L=-iP_{ab}$ and define $J_c^R$ from $Q$ in the same way. Then (1) gives

$$
\begin{aligned}
C_A&=-2\sum_{c=1}^3
\left(S_c^L\otimes J_c^L+S_c^R\otimes J_c^R\right),\\
C_B&=-\sum_{c=1}^3
\left(T_c^L\otimes J_c^L+T_c^R\otimes J_c^R\right).
\end{aligned}
\tag{6}
$$

For example, the anti-Hermitian spin generator corresponding to $L_{ab}$ in the first factor is $\frac12\sum_\alpha\gamma_{a\alpha}\gamma_{b\alpha}$. Its factor of $1/2$ gives the factor two in the first line of (6). The vector generator corresponding to $L_{ab}$ has matrix entries $\delta_{ca}\delta_{db}-\delta_{cb}\delta_{da}$ on the first spatial factor, giving the second line. These identities use only the linear commutator pattern (1).

## Spinor branching

Under this embedding of $\operatorname{Spin}(3)\times\operatorname{Spin}(3)$ in $\operatorname{Spin}(9)$,

$$
S=U_+\oplus U_- ,
\qquad
U_+=V_{3/2}\otimes V_{1/2},
\qquad
U_-=V_{1/2}\otimes V_{3/2}.
\tag{7}
$$

A direct weight calculation establishes the restriction. The weights of $V_1\otimes V_1$ are $(m,n)$ with $m,n\in\{-1,0,1\}$. Choose representatives of its four nonzero opposite pairs as

$$
\lambda_1=(1,1),\quad\lambda_2=(1,0),\quad
\lambda_3=(1,-1),\quad\lambda_4=(0,1).
\tag{8}
$$

The spinor weights are $\frac12\sum_{r=1}^4\varepsilon_r\lambda_r$, with all 16 choices $\varepsilon_r=\pm1$. The weights with first coordinate $\pm3/2$ and second coordinate $\pm1/2$ occur once, the weights with coordinates $\pm1/2,\pm3/2$ occur once, and the four weights $(\pm1/2,\pm1/2)$ occur twice. This is exactly the weight multiset of the two eight-dimensional summands in (7).

## Elementary spin channel

For $s\in\{1/2,3/2\}$, the tensor product $V_s\otimes V_{1/2}$ contains one copy of $V_1$. Choose an isometric intertwiner

$$
W_s:V_1\longrightarrow V_s\otimes V_{1/2}
\tag{9}
$$

onto that copy, and define

$$
\mathcal C_s(X)=W_s^*(X\otimes I_2)W_s,
\qquad X\in\operatorname{End}(V_s).
\tag{10}
$$

This map is completely positive and unital. Covariance and irreducibility imply that it preserves normalized trace:

$$
\frac13\operatorname{Tr}\mathcal C_s(X)
=\frac1{2s+1}\operatorname{Tr}X.
\tag{11}
$$

Indeed, the left side is an invariant linear functional on $\operatorname{End}(V_s)$, hence a multiple of the trace, and unitality fixes the multiple.

Let $J_c^{(s)}$ be the Hermitian generators on $V_s$. Covariance gives $\mathcal C_s(J_c^{(s)})=\alpha_sJ_c^{(1)}$. To compute the coefficient, dot the source generator with the total spin on the spin-one summand. Since the total Casimir is two,

$$
2\alpha_s
=\frac{2+s(s+1)-3/4}{2},
\qquad
\alpha_{3/2}=\frac54,
\quad \alpha_{1/2}=\frac12.
\tag{12}
$$

The tensor-product channels

$$
\mathcal C_+=\mathcal C_{3/2}\otimes\mathcal C_{1/2},
\qquad
\mathcal C_-=\mathcal C_{1/2}\otimes\mathcal C_{3/2}
\tag{13}
$$

therefore map $\operatorname{End}(U_\pm)$ to $\operatorname{End}(V)$, are unital and preserve normalized trace, and have left/right generator coefficients $(5/4,1/2)$ and $(1/2,5/4)$ respectively.

## Balanced spatial channel

Set $\mathcal W=U_+\oplus U_-\oplus\mathbb C^2$, of dimension 18, and use $V\oplus V$ as the 18-dimensional target. For $X\in\operatorname{End}(\mathcal W)$ let $X_+,X_-,X_0$ be its three diagonal blocks. With $\tau_d=d^{-1}\operatorname{Tr}$, define

$$
\begin{gathered}
Z(X)=\frac49\mathcal C_+(X_+)
+\frac49\mathcal C_-(X_-)
+\frac19\tau_2(X_0)I_9,\\
\mathcal F(X)=Z(X)\oplus Z(X).
\end{gathered}
\tag{14}
$$

Block compression, the two spin channels, and the scalar trace channel are completely positive, so $\mathcal F$ is completely positive. Its unitality follows from $4/9+4/9+1/9=1$. Equation (11) gives

$$
\operatorname{Tr}\mathcal F(X)
=2\left[\frac49\frac98\operatorname{Tr}X_+
+\frac49\frac98\operatorname{Tr}X_-
+\frac19\frac92\operatorname{Tr}X_0\right]
=\operatorname{Tr}X.
\tag{15}
$$

Thus $\mathcal F$ is also trace-preserving. For each generator and either factor,

$$
\mathcal F(S_c^{L,R}\oplus0_2)
=\frac49\left(\frac54+\frac12\right)
\left(T_c^{L,R}\oplus T_c^{L,R}\right)
=\frac79\left(T_c^{L,R}\oplus T_c^{L,R}\right).
\tag{16}
$$

Together with (6), complete positivity permits extension by the identity on arbitrary color space and yields

$$
(\mathcal F\otimes\operatorname{id}_{\mathcal R})(C_A\oplus0_{2n})
=\frac{14}{9}C_B\oplus\frac{14}{9}C_B.
\tag{17}
$$

This proves (4). More generally, a unital trace-preserving positive map decreases Hermitian eigenvalue lists in majorization order. To see this directly, write the sum of the largest $k$ eigenvalues of the image as $\operatorname{Tr}P\mathcal F(X)$ for a rank-$k$ projection $P$. The adjoint sends $P$ to an operator between zero and identity with trace $k$, whose pairing with $X$ is at most the sum of the largest $k$ eigenvalues of $X$. Equality of total traces supplies the final majorization condition. The same argument applies after tensoring by the color identity because the maps here are completely positive.

For the coefficient needed in (2), let $\mathcal E(X)=\tau_{18}(X)I_{18}$ and define

$$
\mathcal T=\frac9{14}\mathcal F+\frac5{14}\mathcal E.
\tag{18}
$$

This is again completely positive, unital, and trace-preserving. Each spin generator has zero trace, so

$$
(\mathcal T\otimes\operatorname{id}_{\mathcal R})(C_A\oplus0_{2n})
=C_B\oplus C_B.
\tag{19}
$$

The same map fixes every matrix $I_{18}\otimes\Lambda$. In the natural block identifications, (19) therefore gives the exact operator identity

$$
\boxed{
(\mathcal T\otimes\operatorname{id}_{\mathcal R})
\left(A^2\oplus\Lambda\oplus\Lambda\right)
=H\oplus H.
}
\tag{20}
$$

There is no need to diagonalize $\Lambda$, to restrict to irreducible color modules, or to commute $\Lambda$ through any curvature coefficient.

The undeformed channel supplies a further operator inequality. Let $H_{14/9}=I_9\otimes\Lambda+(14/9)C_B$. Replacing $\mathcal T$ by $\mathcal F$ in (20) gives $H_{14/9}\oplus H_{14/9}$ as the image of the same positive source. Consequently

$$
H_{14/9}\ge0,
\qquad C_B\ge-\frac9{14}I_9\otimes\Lambda.
\tag{21}
$$

These are operator inequalities even when the two summands do not commute.

## Transfer to the bosonic matrix

Majorization in (20) and concavity imply

$$
\frac12\operatorname{Tr}\varphi(A^2)
+\operatorname{Tr}\varphi(\Lambda)
\le\operatorname{Tr}\varphi(H).
\tag{22}
$$

All spectra here lie in $[0,\|A\|^2]$. Indeed, normalized partial trace over the spinor space sends $A^2$ to $\Lambda$, so $\|\Lambda\|\le\|A\|^2$. The unital positive map in (20) then bounds $\|H\|$ by the same number; also $0\le M,DD^*\le H$. The strengthened $H_{14/9}$ has the same spectral bound by the same argument using $\mathcal F$.

For positive $M$ and $DD^*$, trace concavity gives

$$
\operatorname{Tr}\varphi(H)
\le\operatorname{Tr}\varphi(M)+\operatorname{Tr}\varphi(DD^*)
=\operatorname{Tr}\varphi(M)+\operatorname{Tr}\varphi(\Lambda).
\tag{23}
$$

A direct proof of the inequality takes the positive Gram matrix of the horizontal matrix $[M^{1/2},(DD^*)^{1/2}]$. Its nonzero spectrum equals that of $H$; pinching its two diagonal blocks gives $M\oplus DD^*$. Concavity under this pinching and $\varphi(0)=0$ give (23). The last equality uses $D^*D=\Lambda$ and the coincidence of the nonzero spectra of $D^*D$ and $DD^*$. Cancellation between (22) and (23) proves (2), including all common color kernels and all bosonic and fermionic zero modes.

## Actual representation family

For the tuple (3), let $\rho$ be the induced anti-Hermitian Lie-algebra action on the traceless complex color space. Then $D_{a\alpha}=i\rho(L_{a,\alpha+3})$. The elementary orthogonal commutator formula gives

$$
[L_{a,\alpha+3},L_{b,\beta+3}]
=-\delta_{\alpha\beta}L_{ab}
-\delta_{ab}L_{\alpha+3,\beta+3}.
\tag{24}
$$

Thus (1) holds with $P_{ab}=\rho(L_{ab})$ and $Q_{\alpha\beta}=\rho(L_{\alpha+3,\beta+3})$. No representation classification is required. The matrices in (3) are Hermitian and traceless because $\mathfrak{so}(6)$ is semisimple.

If a finite-dimensional representation has a nontrivial summand, its Lie-algebra differential is faithful because $\mathfrak{so}(6)$ is simple. The nine distinct cross-block generators are linearly independent, so the tuple has spatial rank nine. If $\sum_{a,\alpha}z_{a\alpha}L_{a,\alpha+3}$ commutes with every cross-block generator, then for each fixed $\beta$ and any $a\ne b$, its commutator with $L_{b,\beta+3}$ has $L_{ab}$ coefficient $-z_{a\beta}$. Hence all coefficients vanish. Faithfulness proves the assertion about commuting spatial combinations.

The four-dimensional chiral spin representation gives, up to compatible generator signs and bases, the nine matrices $\frac12\sigma_a\otimes\sigma_\alpha$. Adding trivial summands gives a full-nine actual example at every matrix size $N\ge4$. The theorem includes every higher Spin(6) representation and arbitrary mixtures of them; the four-dimensional case is only its smallest illustration.

## Strict deficit

The full concave comparison gives an explicit strict bound at every positive time. Set

$$
\mathcal C=\sum_{i<j}\|[D_i,D_j]\|_{\mathrm{HS}}^2,
\qquad K=\|A\|.
\tag{25}
$$

The universal fourth-moment identity from [the orthogonal-coset analysis](core-orthogonal-coset-pressure.md) is

$$
\frac12\operatorname{Tr}A^4-\operatorname{Tr}M^2=8\mathcal C.
\tag{26}
$$

If $-\varphi''\ge k\ge0$ on $[0,K^2]$, apply (2) to the concave function $\varphi(s)+ks^2/2$. Equation (26) gives

$$
\operatorname{Tr}\varphi(M)-\frac12\operatorname{Tr}\varphi(A^2)
\ge4k\mathcal C.
\tag{27}
$$

For $\varphi(s)=\log\cosh(c\sqrt s)$, the established positive decreasing function

$$
f(x)=\frac{\tanh x-x\operatorname{sech}^2x}{x^3},
\qquad f(0)=\frac23,
\tag{28}
$$

satisfies $-\varphi''(s)=c^4f(c\sqrt s)/4$. Taking $k=c^4f(cK)/4$ in (27) yields the explicit all-time oscillator-pressure bound

$$
\boxed{
\mathcal P_c
:=\frac12\operatorname{Tr}\log\cosh(c|A|)
-\operatorname{Tr}\log\cosh(c\sqrt M)
\le-c^4f(cK)\mathcal C,
\qquad c\ge0.
}
\tag{29}
$$

It is strict for $c>0$ whenever $\mathcal C>0$. Every nontrivial Spin(6) tuple in (3) has this property. This coefficient also supplies the strict center estimate used by the existing uniform-time perturbation argument.

## Scope

The spatial channel proves the full concave comparison on an entire Lie-algebra curvature pattern, beyond a finite representation list. Its actual Spin(6) consequence is independent of the earlier [Spin(10) orthogonal-coset theorem](core-orthogonal-coset-pressure.md) and [two-row extension](core-two-row-curvature-majorization.md). The two constructions use different embeddings of the nine-dimensional spatial space and neither theorem identifies arbitrary nine Hermitian matrices with its special family.

The strict pressure and uniform-time perturbation arguments from [the existing stability analysis](core-uniform-time-pressure-stability.md) can use (2) at every noncommuting tuple in this family. The present result does not show that physical low-energy packets select these tuples, does not prove a global source-weighted heat estimate, and does not settle the original point-spectrum question.

The branching, channel coefficient, normalization, and operator identities above are complete finite-dimensional derivations. No numerical diagonalization or external representation table is a premise. A helper derived the branching independently from the sixteen spinor weights and checked the curvature normalization. No finite scan of color types was needed.
