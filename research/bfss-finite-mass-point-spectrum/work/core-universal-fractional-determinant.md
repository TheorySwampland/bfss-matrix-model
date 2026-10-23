# Universal fractional determinant and BFSS pressure comparison

**Batch 79 update.** The [sharp remainder theorem](core-sharp-universal-pressure-deficit.md) improves the logarithmic coefficient to four, proves the exact positive decomposition, and replaces the top frequency by a weighted sixth-moment ratio when useful. The universal function class and the original nonquantitative theorem remain unchanged.

## Result

For every positive matrix $X$ on $\mathbb C^d\otimes\mathcal R$, with $d\ge2$, define spatial transpose $\tau$ and

$$
\mathscr R(X)=I_d\otimes\operatorname{Tr}_{\mathbb C^d}X-X^\tau,
\qquad M=\mathscr R(X),\qquad H=M+X.
\tag{1}
$$

Then, for every $u\ge0$,

$$
\boxed{
\log\det(I+uM)\ge\frac{d-1}{d}\log\det(I+uH).
}
\tag{2}
$$

The proof applies to arbitrary positive $X$, not only to Gram matrices of Hermitian tuples. More generally, (2) holds with $\operatorname{Tr}f$ in place of $\log\det(I+u\,\cdot)$ for every function admitting the positive representation

$$
f(s)=a s+\int_{(0,\infty)}\frac{s}{s+t}\,d\mu(t),
\qquad a\ge0,\quad\mu\ge0,
\tag{3}
$$

with finite integrals on the spectra in question. This includes $\log(1+us)$, $\sqrt s$, and $\log\cosh(c\sqrt s)$. No comparison for all ordinary concave functions is claimed.

For an arbitrary Hermitian nine-tuple $D_i$, let $A=\sum_i\gamma_i\otimes D_i$ and let $M=L^*L$ be the standard averaged bosonic matrix. Combining (2) with the gamma compression proves

$$
\boxed{
\log\det(I+uM)\ge\frac12\log\det(I+uA^2),
\qquad u\ge0.
}
\tag{4}
$$

Consequently the actual BFSS choice $D_i=\operatorname{ad}_{y_i}$ satisfies the averaged oscillator-pressure comparison at every time. With

$$
\mathcal C=\sum_{i<j}\|[D_i,D_j]\|_{\mathrm{HS}}^2,
\qquad K=\|A\|,
\tag{5}
$$

the quantitative conclusions are

$$
\begin{gathered}
\log\det(I+uM)-\frac12\log\det(I+uA^2)
\ge\frac{28}{9}\frac{u^2\mathcal C}{(1+uK^2)^2},\\
\mathcal P_c:=\frac12\operatorname{Tr}\log\cosh(c|A|)
-\operatorname{Tr}\log\cosh(c\sqrt M)
\le-\frac79c^4f_0(cK)\mathcal C,\\
f_0(x)=\frac{\tanh x-x\operatorname{sech}^2x}{x^3},
\qquad f_0(0)=\frac23.
\end{gathered}
\tag{6}
$$

For $K>0$, the zero-point excess obeys

$$
\boxed{
\operatorname{Tr}\sqrt M-\frac12\operatorname{Tr}|A|
\ge\frac79\frac{\mathcal C}{K^3}.
}
\tag{7}
$$

These are universal finite-dimensional results, pending independent review. They settle the averaged local determinant and pressure comparisons pursued in the preceding notes. They do not by themselves settle physical source capture, the global heat comparison, or the original increasing-rank positive point-spectrum question. This is a batch 78 internal derivation. The exact unit `ENTRY.md` was reread in full; the forum was closed and no partner unit was used.

## Gamma channel factorization

Choose Hermitian Clifford generators $\gamma_1,\ldots,\gamma_d$ on a spin space $S$ of dimension $s$, with the usual normalized two- and four-generator trace identities. One may use the full complex Clifford representation when necessary; the construction does not require real matrices. Define

$$
W:\mathbb C^d\longrightarrow S\otimes S,
\qquad We_i=\frac1{\sqrt s}\operatorname{vec}(\gamma_i),
\qquad
Q(Z)=W^*(Z\otimes I_s)W.
\tag{8}
$$

Use the vectorization convention for which the matrix entries are

$$
Q(Z)_{ij}=\frac1s\operatorname{Tr}(\gamma_iZ\gamma_j).
\tag{9}
$$

The map is completely positive and unital. Its adjoint for ordinary, unnormalized matrix trace is

$$
Q^*(B)=\frac1s\sum_{i,j}\gamma_i\gamma_j B_{ij},
\qquad Q^*(I_d)=\frac ds I_s.
\tag{10}
$$

Thus

$$
T=\frac sd Q^*
\tag{11}
$$

is also completely positive and unital. These formulas extend by the identity on every color space $\mathcal R$; the entries $B_{ij}$ then act on color rather than being scalars.

The decisive identity follows from the four-generator trace:

$$
\begin{aligned}
(QQ^*B)_{kl}
&=\frac1{s^2}\sum_{i,j}
\operatorname{Tr}(\gamma_k\gamma_i\gamma_j\gamma_l)B_{ij}\\
&=\frac1s\left(B_{kl}-B_{lk}
+\delta_{kl}\sum_iB_{ii}\right).
\end{aligned}
\tag{12}
$$

If $\Phi=\mathscr R+\operatorname{id}$ and $\Psi=\Phi/d$, this proves the factorization

$$
\boxed{QT=\Psi=\frac{\mathscr R+\operatorname{id}}d.}
\tag{13}
$$

The dimensions and adjoint normalization are essential: $T=(s/d)Q^*$, rather than $Q^*$ itself, is the unital reverse channel. Both $Q$ and $T$ preserve normalized trace. The reduction map $\mathscr R$ is completely positive because its spatial Choi matrix is $I-\mathrm{Swap}\ge0$, so $M$ and $H$ in (1) are positive.

## Weighted resolvent inequality

For any strictly positive $Z$, complete positivity and unitality of $Q$ give the inverse Jensen inequality

$$
(QZ)^{-1}\le Q(Z^{-1}).
\tag{14}
$$

For a direct proof, apply $Q$ at matrix level two to the positive block matrix with entries $Z,I,I,Z^{-1}$ and take its Schur complement.

Let $Y>0$ on $\mathbb C^d\otimes\mathcal R$, with $n=\dim\mathcal R$. Apply (14) to $TY$ and pair with the positive matrix $Y$. Equations (10)–(13) give

$$
\begin{aligned}
\operatorname{Tr}Y(\Psi Y)^{-1}
&\le\operatorname{Tr}YQ((TY)^{-1})\\
&=\operatorname{Tr}Q^*(Y)(TY)^{-1}
=\frac ds\operatorname{Tr}(TY)(TY)^{-1}
=dn.
\end{aligned}
\tag{15}
$$

Now take $Y=X+(t/d)I$ with $t>0$. Since $\Psi$ is unital, $\Psi Y=(H+tI)/d$. Rearrangement of (15) yields

$$
\boxed{
\operatorname{Tr}X(H+tI)^{-1}
\le\frac1d\operatorname{Tr}H(H+tI)^{-1},
\qquad t>0.
}
\tag{16}
$$

This is the weighted resolvent inequality proposed in the preceding exploration. It needs neither a Hermitian Gram factorization of $X$ nor a commutator-square estimate.

## Fractional trace comparison

Since $X\le H$, it vanishes on $\ker H$. Work on the support of $H$ and set

$$
Z=H^{-1/2}XH^{-1/2},\qquad 0\le Z\le I,
\qquad C=(I-Z)^{1/2}.
\tag{17}
$$

The positive matrices $M=H^{1/2}C^2H^{1/2}$ and $CHC$ have the same nonzero spectrum. Every function in (3) is operator concave and has $f(0)=0$. Compression Jensen therefore gives

$$
\begin{aligned}
\operatorname{Tr}f(M)
&=\operatorname{Tr}f(CHC)
\ge\operatorname{Tr}C f(H)C\\
&=\operatorname{Tr}f(H)
-\operatorname{Tr}f(H)H^{-1}X.
\end{aligned}
\tag{18}
$$

Here $H^{-1}$ is the support inverse. Compression Jensen follows by compressing $\operatorname{diag}(H,0)$ with the isometry having components $C$ and $(I-C^2)^{1/2}$; operator concavity gives the compression inequality. For the kernels $s/(s+t)$, operator concavity itself follows from (14); the linear part and positive integrals preserve it.

Integrate (16) against the measure in (3). The linear term uses $\operatorname{Tr}X=\operatorname{Tr}H/d$. Thus

$$
\operatorname{Tr}f(H)H^{-1}X
\le\frac1d\operatorname{Tr}f(H).
\tag{19}
$$

Equations (18)–(19) prove

$$
\boxed{
\operatorname{Tr}f(M)\ge\frac{d-1}{d}\operatorname{Tr}f(H).
}
\tag{20}
$$

In particular, the choice $f(s)=s/(s+t)$ gives the universal effective-rank comparison, and its limit as $t\downarrow0$ gives the rank inequality. The logarithmic case follows from

$$
\log(1+us)=\int_{1/u}^{\infty}\frac{s}{s+t}\,\frac{dt}{t},
\qquad u>0,
\tag{21}
$$

while $\sqrt s=\pi^{-1}\int_0^\infty s(s+t)^{-1}t^{-1/2}\,dt$. This proves (2) and the asserted function class without extending the claim to all ordinary concave functions.

## BFSS transfer

Let $D_1,\ldots,D_9$ be any Hermitian operators on $\mathcal R$. Set

$$
\begin{gathered}
\Lambda=\sum_iD_i^2,\qquad
Dw=(D_iw)_i,\qquad X=DD^*,\\
M_{ij}=\delta_{ij}\Lambda-D_jD_i,\qquad
H=M+DD^*,\qquad H_{ij}=\delta_{ij}\Lambda+[D_i,D_j],\\
A=\sum_i\gamma_i\otimes D_i.
\end{gathered}
\tag{22}
$$

Since $X_{ij}=D_iD_j$, the reduction formula gives exactly $M=\mathscr R(X)$. The same gamma channel, now with $d=9$ and $s=16$, satisfies

$$
Q(A^2)=H,
\qquad \operatorname{Tr}Q(B)=\frac9{16}\operatorname{Tr}B.
\tag{23}
$$

Operator Jensen for a function in (3) and normalized trace preservation imply

$$
\operatorname{Tr}f(H)\ge\frac9{16}\operatorname{Tr}f(A^2).
\tag{24}
$$

Combining (20) and (24),

$$
\boxed{
\operatorname{Tr}f(M)\ge\frac89\operatorname{Tr}f(H)
\ge\frac12\operatorname{Tr}f(A^2).
}
\tag{25}
$$

This proves (4). It includes all color kernels and bosonic or fermionic zero modes. Positivity and unitality also give $0\le M\le H\le K^2I$, where $K=\|A\|$.

## Strict deficit

The gamma-channel variance has the exact trace

$$
\operatorname{Tr}\left[Q(A^4)-H^2\right]=7\mathcal C.
\tag{26}
$$

Indeed, $\operatorname{Tr}A^4=16\operatorname{Tr}\Lambda^2+16\mathcal C$, whereas $\operatorname{Tr}H^2=9\operatorname{Tr}\Lambda^2+2\mathcal C$; equation (23) gives (26). These identities follow directly from the Clifford traces and $\operatorname{Tr}_{\mathbb C^9}C_B=0$.

For $f_u(s)=\log(1+us)$ on $[0,K^2]$, one has $-f_u''(s)\ge u^2/(1+uK^2)^2$. Apply normalized trace Jensen to the concave scalar function $f_u(s)+u^2s^2/[2(1+uK^2)^2]$. Trace Jensen here follows by scalar Jensen in the eigenvectors of the channel output and normalized trace preservation; it does not require this adjusted function to be operator concave. Equation (26) yields

$$
\begin{aligned}
J_Q(u)&:=\operatorname{Tr}\log(I+uH)
-\frac9{16}\operatorname{Tr}\log(I+uA^2)\\
&\ge\frac72\frac{u^2\mathcal C}{(1+uK^2)^2}.
\end{aligned}
\tag{27}
$$

The fractional comparison then gives

$$
\Delta(u):=\log\det(I+uM)-\frac12\log\det(I+uA^2)
\ge\frac89J_Q(u)
\ge\frac{28}{9}\frac{u^2\mathcal C}{(1+uK^2)^2},
\tag{28}
$$

which is strict for every $u>0$ whenever $\mathcal C>0$.

The positive product for $\cosh$ gives

$$
\log\cosh(c\sqrt s)=\sum_{k=0}^{\infty}\log(1+u_ks),
\qquad u_k=\frac{4c^2}{\pi^2(2k+1)^2}.
\tag{29}
$$

The series and its first two derivatives converge on the finite spectral interval. Twice differentiating at $s=K^2$ gives

$$
\sum_{k=0}^{\infty}\frac{u_k^2}{(1+u_kK^2)^2}
=\frac{c^4}{4}f_0(cK).
\tag{30}
$$

Summing (28) proves the pressure estimate in (6). The function $f_0$ is positive for positive argument because the numerator vanishes at zero and has derivative $2x\operatorname{sech}^2x\tanh x>0$. Dividing the pressure inequality by $c$ and letting $c\to\infty$ gives (7), since $\log\cosh(c\sqrt s)/c\to\sqrt s$ and $c^3f_0(cK)\to K^{-3}$. If $K=0$, then every $D_i=0$ and all deficits vanish.

## Scope

The proof establishes the universal averaged determinant, pressure, and zero-point comparisons for arbitrary Hermitian color operators, hence for actual BFSS adjoint operators. The weaker coefficient $8/9$ in the balanced gamma channel is no longer an obstruction: the adjoint factorization (13) proves the missing fractional Gram bridge directly.

The earlier special-family full ordinary-concave comparisons remain stronger in their function class and in their pressure coefficient. The present theorem proves the universal positive Stieltjes class and a pressure coefficient $7/9$. It does not assert ordinary spectral majorization for arbitrary tuples. No numerical optimization, finite scan, old certificate rerun, or representation classification is a premise of the proof.

The result closes the local averaged-pressure obstruction identified in [the previous remainder analysis](core-gamma-channel-remainder.md). Establishing that physical low-energy sources admit the required local-to-global assembly remains a separate task, and the original spectral existence question is not declared solved.
