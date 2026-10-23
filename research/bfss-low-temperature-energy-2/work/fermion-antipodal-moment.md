# Fermion antipodal moment

The geometric estimate in this note reduces the actual maximally mixed fermion-singlet variance to a single pair moment. The later [global antipodal bound](fermion-global-antipodal-bound.md) proves that moment is rank-uniform, giving \(\operatorname{Var}_s(A_N)=\Theta(N^2)\) and normalized singlet-trace squared \(L^2\) error \(O(N^{-2})\). The conditional-density argument retained below gives the earlier, weaker upper bound \(O(N^{5/2})\).

For the actual singlet angular law, define

\[
\mathfrak m_{4,N}
=\mathbb E_{\nu_N}\sec^4\frac{\theta_1-\theta_2}{2}.
\]

The exact Bochner identity and an elementary root estimate give

\[
\boxed{
\frac{\operatorname{Var}_s(A_N)}{N^2-1}
\le \frac{504}{5}\,\mathfrak m_{4,N}.
}
\tag{1}
\]

An independent conditional-density argument below proves

\[
\mathfrak m_{4,N}\le C_8\sqrt{9N-17},
\qquad
C_8=\left[\frac{24}{\sin^2(\pi/8)\cos^{16}(\pi/8)}\right]^{1/4}
\approx4.911.
\]

Consequently, this conditional-density argument gives an actual singlet variance bound \(O(N^{5/2})\). The rank-uniform single pair bound needed for the extensive variance is now established in the linked global comparison. All expectations here use the actual \(\nu_N\) law: replacing the density by a reference ensemble or conditioning on one angular cell does not suffice.

The [entry](../ENTRY.md) was read in full. The normalization and the relation to the physical operator are those of the [fermion Casimir character](fermion-casimir-character.md). The result has not undergone independent review.

## Angular identity

Work on the tracezero angle hyperplane, with roots \(\alpha_{ij}=e_i-e_j\) of squared length two. Put

\[
\begin{aligned}
x_{ij}&=\frac{\theta_i-\theta_j}{2},
&t_{ij}&=\tan x_{ij},
&a_{ij}&=\sec^2x_{ij},\\
h&=\sum_{i<j}\log|2\cos x_{ij}|,
&g&=\nabla h,
&R&=|g|^2,\\
H_0&=-\nabla^2h
=\frac14\sum_{i<j}a_{ij}\alpha_{ij}\alpha_{ij}^{\mathsf T},\\
H_w&=\frac12\sum_{i<j}\csc^2x_{ij}\alpha_{ij}\alpha_{ij}^{\mathsf T}.
\end{aligned}
\tag{2}
\]

All traces can also be taken in \(\mathbb R^N\), because these matrices annihilate the constant vector. The density is

\[
d\nu_N\propto
\prod_{i<j}|2\sin x_{ij}|^2|2\cos x_{ij}|^{16}\,d\theta.
\tag{3}
\]

Let \(w=\prod_{i<j}|2\sin x_{ij}|^2\), \(q=\nabla\log w\), and

\[
\mathcal L=\Delta+(q+16g)\cdot\nabla.
\]

Then \(\mathcal L\) is symmetric in \(\nu_N\), and

\[
-\nabla^2\log\nu_N=H_w+16H_0.
\tag{4}
\]

The Weyl-vector character eigenvalue is \(c=N(N^2-1)/4\). The radial group-Laplacian identity \(\Delta h+q\cdot g=-c-R\) therefore gives

\[
\mathcal Lh=-c+15R,
\qquad
\mathbb E R=\frac c{15}.
\tag{5}
\]

Because \(\nabla R=-2H_0g\), integration by parts gives

\[
15\operatorname{Var}(R)
=\mathbb E[R\mathcal Lh]
=-\mathbb E[\nabla R\cdot g]
=2\mathbb E[g^{\mathsf T}H_0g].
\tag{6}
\]

The Euclidean weighted Bochner formula is

\[
\begin{aligned}
\frac12\mathcal LR
&=\operatorname{tr}H_0^2
+g\cdot\nabla(\mathcal Lh)
+g^{\mathsf T}(H_w+16H_0)g\\
&=\operatorname{tr}H_0^2
+g^{\mathsf T}H_wg
-14g^{\mathsf T}H_0g.
\end{aligned}
\]

After integration and substitution of (6), this becomes the exact closure

\[
\boxed{
105\operatorname{Var}_{\nu_N}(R)
=\mathbb E_{\nu_N}
\left[\operatorname{tr}H_0^2+g^{\mathsf T}H_wg\right].
}
\tag{7}
\]

These integrations can be justified by deleting thin neighborhoods of the sine and cosine zero hyperplanes and then taking the cutoff limit. At a cosine zero, the density has a sixteenth-order zero, while the differentiated quantities in (5)–(7) introduce at most fourth-order poles in each corresponding factor. At an ordinary collision, \(h\) is smooth and its normal derivative vanishes linearly, cancelling the potentially singular terms from \(q\) and \(H_w\). The product factors also control intersections. No boundary term survives.

## Root estimate

For distinct \(i,j,k\), the tangent subtraction formula gives

\[
t_{ik}-t_{jk}
=t_{ij}(1+t_{ik}t_{jk}),
\qquad
a_{ij}(1+t_{ik}t_{jk})^2=a_{ik}a_{jk}.
\tag{8}
\]

Since \(g_i=-\frac12\sum_{j\ne i}t_{ij}\), it follows that

\[
g_i-g_j=-\frac{t_{ij}}2B_{ij},
\qquad
B_{ij}=2+\sum_{k\ne i,j}(1+t_{ik}t_{jk}).
\tag{9}
\]

In particular, the apparent collision pole cancels exactly:

\[
g^{\mathsf T}H_wg
=\frac18\sum_{i<j}a_{ij}B_{ij}^2.
\tag{10}
\]

Apply Cauchy–Schwarz to the \(N\) entries consisting of two copies of \(1\) and the \(N-2\) remaining summands in (9). By (8),

\[
a_{ij}B_{ij}^2
\le N\left(2a_{ij}
+\sum_{k\ne i,j}a_{ik}a_{jk}\right).
\tag{11}
\]

Define

\[
S=\sum_{i<j}a_{ij},
\qquad
S_4=\sum_{i<j}a_{ij}^2,
\qquad
U=\sum_i\sum_{\substack{j<k\\j,k\ne i}}a_{ij}a_{ik}.
\tag{12}
\]

The triple sum obtained by summing (11) over \(i<j\) equals \(U\). Direct multiplication of the weighted graph Laplacian in (2) yields

\[
\operatorname{tr}H_0^2=\frac{2S_4+U}{8}.
\tag{13}
\]

Since \(a_{ij}\ge1\), equations (10)–(13) imply the pointwise inequality

\[
\boxed{
g^{\mathsf T}H_wg
\le\frac N8(2S+U)
\le N\operatorname{tr}H_0^2.
}
\tag{14}
\]

Finally, applying \(ab\le(a^2+b^2)/2\) at each vertex gives

\[
U\le(N-2)S_4,
\qquad
\operatorname{tr}H_0^2\le\frac N8S_4.
\tag{15}
\]

Combining (7), (14), and (15), and then using exchangeability of the angular law, gives

\[
\begin{aligned}
\operatorname{Var}_{\nu_N}(R)
&\le\frac{N(N+1)}{840}\,\mathbb E S_4\\
&=\frac{N^2(N^2-1)}{1680}\,\mathfrak m_{4,N}.
\end{aligned}
\tag{16}
\]

The physical identity \(\operatorname{Var}_s(A_N)=169344\operatorname{Var}_{\nu_N}(R)/N^2\) proves (1), since \(169344/1680=504/5\).

## Triple identity

A separate exact cancellation can help organize higher root sums. For an unordered triple, choose the cyclic orientation

\[
a=t_{ij},\qquad b=t_{jk},\qquad c=t_{ki}.
\]

Then \(abc=a+b+c\). Write \(T_2=\sum_{i<j}t_{ij}^2\). Expanding \(4R=\sum_i(\sum_{j\ne i}t_{ij})^2\) gives

\[
\sum_{i<j<k}(ab+bc+ca)=T_2-2R.
\]

Consequently,

\[
\boxed{
\sum_{i<j<k}a^2b^2c^2
=\sum_{i<j<k}(a+b+c)^2
=NT_2-4R.
}
\tag{17}
\]

In particular, a superficially sixth-degree root sum is exactly quadratic after summing over triples. Another identity is

\[
\begin{aligned}
&\sum_{i<j}a_{ij}\sum_{k\ne i,j}t_{ik}^2t_{jk}^2\\
&\qquad=
\sum_{i<j<k}(a^2b^2+b^2c^2+c^2a^2)
+3NT_2-12R.
\end{aligned}
\tag{18}
\]

Equations (17)–(18) are not needed for the sharper estimate (14).

## Pointwise obstruction

Consider odd \(N=2\ell+1\) and the equally spaced tracezero configuration

\[
\theta_j=\frac{2\pi}{N}\left(j-\frac{N-1}{2}\right),
\qquad j=0,\ldots,N-1.
\tag{19}
\]

There are no sine or cosine zero factors. Pairing opposite differences in the tangent sum gives \(g=0\).

For completeness, set \(z_k=e^{2\pi ik/N}\), \(w_k=\sec^2(\pi k/N)\), and

\[
F_m=\sum_{k=0}^{N-1}w_kz_k^{-m}.
\]

The identity \((1+z_k)^2w_k=4z_k\) gives the periodic recurrence

\[
F_m+2F_{m-1}+F_{m-2}
=4N\mathbf 1_{m\equiv1\pmod N}.
\]

For odd \(N\), its unique solution is

\[
F_m=(-1)^mN(N-2m),
\qquad 0\le m\le N-1.
\tag{20}
\]

Indeed, substitution verifies the recurrence, and its homogeneous operator is invertible because \(-1\) is not an \(N\)-th root of unity. The circulant matrix \(H_0\) has eigenvalues \((F_0-F_m)/4\). For even \(m\), this is \(Nm/2\); for odd \(m\), it is \(N(N-m)/2\). Thus the nonzero eigenvalues are

\[
N,2N,\ldots,\ell N,
\qquad\text{each with multiplicity two}.
\tag{21}
\]

It follows that

\[
\boxed{
g=0,
\qquad
\operatorname{tr}H_0^2
=2N^2\sum_{k=1}^{\ell}k^2
=\frac{N^3(N^2-1)}{12}.
}
\tag{22}
\]

Therefore no pointwise estimate of the form \(\operatorname{tr}H_0^2\le C N^4+k\,g^{\mathsf T}H_0g\), with rank-independent constants, can hold at every angle. This does not disprove a corresponding averaged estimate: the weights of neighborhoods of (19) under the actual law (3) still matter. It also makes no claim about variance within a particular angular cell.

## Conditional density bound

Every observable at issue depends only on angular differences. Adjoining an independent common rotation to the \(SU(N)\) law therefore leaves its expectation unchanged and gives the corresponding \(U(N)\) angular law. This lift permits conditioning on \(\theta_3,\ldots,\theta_N\) while allowing \(\theta_1\) and \(\theta_2\) to vary independently.

For fixed remaining angles, write \(z_k=e^{i\theta_k}\) and

\[
P(z)=\prod_{k=3}^N(z-z_k)(z+z_k)^8,
\qquad
n=\deg P=9(N-2).
\tag{23}
\]

Up to factors independent of \(\theta_1,\theta_2\), the conditional density is

\[
\phi(\theta_1-\theta_2)
|P(e^{i\theta_1})|^2|P(e^{i\theta_2})|^2,
\qquad
\phi(\delta)=\sin^2(\delta/2)\cos^{16}(\delta/2).
\tag{24}
\]

Normalize the one-angle factor to a probability measure

\[
\mu(d\theta)=\rho(\theta)\,d\theta,
\qquad
\rho(\theta)=
\frac{|P(e^{i\theta})|^2}{\int_0^{2\pi}|P(e^{iu})|^2\,du}.
\]

If \(P(z)=\sum_{r=0}^nc_rz^r\), Cauchy–Schwarz and Parseval give the uniform density bound

\[
\rho(\theta)\le K,
\qquad K=\frac{n+1}{2\pi}.
\tag{25}
\]

Set

\[
D=\mathbb E_{\mu\otimes\mu}\phi(\theta_1-\theta_2).
\]

Partition the circle into eight arcs of length \(\pi/4\), and let \(b_j\) be their \(\mu\)-masses. On an arc of mass \(b\), with its ordinary interval coordinate and conditional mean \(m\), the density bound implies

\[
\begin{aligned}
\int (x-m)^2\rho(x)\,dx
&=\int_0^\infty 2r\,\mu(|x-m|>r;\text{ arc})\,dr\\
&\ge\int_0^{b/(2K)}2r(b-2Kr)\,dr
=\frac{b^3}{12K^2}.
\end{aligned}
\]

Here \(m=b^{-1}\int_{\mathrm{arc}}x\rho(x)\,dx\); zero-mass arcs contribute zero. Hence

\[
\int_{\mathrm{arc}}\!\int_{\mathrm{arc}}
(x-y)^2\rho(x)\rho(y)\,dx\,dy
\ge\frac{b^4}{6K^2}.
\tag{26}
\]

For \(|\delta|\le\pi/4\),

\[
\phi(\delta)
\ge
\left[\frac{4\sin(\pi/8)}{\pi}\right]^2
\cos^{16}(\pi/8)\,\delta^2.
\]

Keep only the nonnegative contributions from pairs in the same arc, use (26), and apply \(\sum_{j=1}^8b_j^4\ge8^{-3}\). Together with (25), this yields

\[
\boxed{
D\ge
\frac{\sin^2(\pi/8)\cos^{16}(\pi/8)}{48(n+1)^2}.
}
\tag{27}
\]

The conditional fourth moment is the ratio

\[
\frac{\mathbb E_{\mu\otimes\mu}\psi(\theta_1-\theta_2)}{D},
\qquad
\psi(\delta)=\sin^2(\delta/2)\cos^{12}(\delta/2).
\]

Since \(\psi=\phi^{3/4}(\sin^2(\delta/2))^{1/4}\), Hölder's inequality gives

\[
\mathbb E\psi
\le D^{3/4}
\left(\mathbb E\sin^2\frac{\theta_1-\theta_2}{2}\right)^{1/4}.
\]

Under the product measure, the remaining expectation is

\[
\mathbb E_{\mu\otimes\mu}
\sin^2\frac{\theta_1-\theta_2}{2}
=\frac{1-|\int e^{i\theta}\mu(d\theta)|^2}{2}
\le\frac12.
\]

Therefore (27) implies the conditional bound

\[
\frac{\mathbb E\psi}{D}
\le(2D)^{-1/4}
\le C_8\sqrt{n+1}.
\]

The right-hand side is independent of the conditioned angles. Averaging with their actual marginal law and substituting \(n+1=9N-17\) proves

\[
\boxed{
\begin{aligned}
\mathfrak m_{4,N}
&\le C_8\sqrt{9N-17},\\
\operatorname{Var}_s(A_N)
&\le\frac{504}{5}C_8(N^2-1)\sqrt{9N-17}.
\end{aligned}
}
\tag{28}
\]

This proof controls all angular cells together, including configurations in which the two selected eigenvalues approach antipodal separation. The remaining loss of \(N^{1/2}\) comes from the degree-based bound (25) and the resulting denominator estimate (27); the argument does not show a rank-uniform fourth moment.

## Exact finite-rank value

The [exact pair-moment script](exact-antipodal-moment.py) uses the coefficient polynomial \(\mathcal P_N=\prod_{i<j}(z_i-z_j)(z_i+z_j)^8\) from the character formula. If \(\|\cdot\|_{\mathrm{coeff}}^2\) denotes the sum of squared coefficients, then Parseval gives

\[
\mathfrak m_{4,N}
=16\,
\frac{\|\mathcal P_N/(z_1+z_2)^2\|_{\mathrm{coeff}}^2}
{\|\mathcal P_N\|_{\mathrm{coeff}}^2}.
\tag{29}
\]

The quotient is a polynomial. The exact rational [recorded output](exact-antipodal-moment.json) gives:

| Rank \(N\) | Exact \(\mathfrak m_{4,N}\) | Decimal |
| ---: | ---: | ---: |
| 2 | \(96/65\) | 1.4769230769 |
| 3 | \(11198747416/7850475795\) | 1.4265055658 |
| 4 | \(30166210490250882392/21535421867639694729\) | 1.4007717460 |

These values suggest that the bound (28) has room for improvement. They do not establish boundedness or convergence as \(N\to\infty\).

## Singlet-trace concentration

Let \(\tau_s(B)=\operatorname{Tr}_s(B)/\operatorname{Tr}_s(1)\). The established exact mean is \(\tau_s(A_N)=-51(N^2-1)/5\). Hence (28) yields

\[
\begin{aligned}
\tau_s\!\left[\left(\frac{A_N}{N^2}+\frac{51}{5}\right)^2\right]
&=\frac{\operatorname{Var}_s(A_N)}{N^4}
+\frac{2601}{25N^4}\\
&\le\frac{504C_8}{5}\,
\frac{(N^2-1)\sqrt{9N-17}}{N^4}
+\frac{2601}{25N^4}\\
&=O(N^{-3/2}).
\end{aligned}
\tag{30}
\]

Likewise, the exact mean \(\tau_s(C_+)=16N(N^2-1)/15\) and variance relation \(\operatorname{Var}_s(C_+)=N^2\operatorname{Var}_s(A_N)/54\) give

\[
\tau_s\!\left[\left(\frac{C_+}{N^3}-\frac{16}{15}\right)^2\right]
=O(N^{-3/2}).
\tag{31}
\]

These are concentration statements for the actual normalized singlet trace. The later [global bound](fermion-global-antipodal-bound.md) improves both squared \(L^2\) rates to \(O(N^{-2})\). Neither argument establishes collapse of the full spectral width or a finite-source pressure limit.
