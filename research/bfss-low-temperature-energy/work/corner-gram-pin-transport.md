# Corner Gram pin transport

The actual Gaussian Gram pin transfers to every naturally dilated corner at normalized cost \(O(1/n)\), uniformly over all larger ranks \(N>n\). A Haar fourth-moment calculation proves the required variance bound with constant \(32\). Splitting the original full pin into corner and boundary pins costs \(O(n)\) in the actual ensemble. At instrument resolution \(1/N\), the complete recorded relative entropy to the resulting genuine physical Gibbs references is consequently \(O(n)\), including its classical label term. The complete charged heat and relative-entropy expression also admits a canonical corner-pin replacement at \(O(1/n)\) normalized cost.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [Gaussian construction](gaussian-gram-conditioning.md), and [pinned Gibbs comparison](gaussian-pinned-gibbs.md) were read. The latter two are completed inputs. All 27 equations and the complete support, countable-sum, and scope arguments pass the [independent review](corner-gram-pin-transport-review.md). All masses remain fixed and positive. The true marginal of a pinned full-rank reference is kept distinct from a canonical rank-\(n\) pinned Gibbs state. The remaining interaction mean force is not estimated here.

## Actual ensemble

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), and \(N>n\ge2\). On the prescribed full-singlet Hilbert space, with every original fermion retained, put
\[
\begin{gathered}
d=N^2-1,\qquad d_n=n^2-1,\qquad
x=\frac nN,\qquad \alpha=\frac{d_n}{d},\qquad
c=\frac{\alpha}{x^2}
=\frac{N^2(n^2-1)}{n^2(N^2-1)}\in[3/4,1],\\
H=H_{N,m},\qquad
\rho=\frac{e^{-\beta H}}{Z_N^s},\qquad
Q_{IJ}=\frac{\operatorname{Tr}(X_IX_J)}N,\qquad
R^2=\sum_I\operatorname{Tr}X_I^2,\\
\langle R^2\rangle_\rho\le C_RN,\qquad
\langle\|Q\|_{\mathrm F}^2\rangle_\rho\le C_Q,\qquad
\langle(\operatorname{tr}Q)^2\rangle_\rho\le9C_Q.
\end{gathered}
\tag{1}
\]
The constants \(C_R,C_Q\) depend on \(m,I\), not on either rank. The final inequality uses positivity of the \(9\times9\) Gram matrix.

Use all original integrated Gaussian bins \(p_j,\rho_j\) at \(0<\epsilon\le1\), with raw centers \(C_j=\epsilon j\in\operatorname{Sym}_9(\mathbb R)\) in Frobenius orthonormal coordinates. No positivity projection is made on these centers. The completed construction gives
\[
\begin{gathered}
e_\epsilon=\frac{5\langle R^2\rangle_\rho}{2N^3\epsilon^2},\qquad
\sum_jp_j\langle H\rangle_j=\langle H\rangle_\rho+e_\epsilon,\\
\sum_jp_j\langle\|Q-C_j\|_{\mathrm F}^2\rangle_j
\le\frac{225}{2}\epsilon^2,\qquad
\sum_jp_j\langle F(X)\rangle_j=\langle F(X)\rangle_\rho
\end{gathered}
\tag{2}
\]
for every integrable multiplication observable \(F\). Every positive-weight branch is physical, even, and has finite separate form moments, fourth radial moment, and all needed cut entropies; their required averages are finite. The bin law has \(H_J\le C_{m,I}+45\log(1/\epsilon)\) and finite second moment \(\sum_jp_j\|C_j\|^2\). These are statements about the complete ensemble, without uniform bounds on individual rare branches.

For fixed \(\kappa>0\), let
\[
\begin{gathered}
U_j=\kappa N^2\|Q-C_j\|_{\mathrm F}^2,\qquad
H_j^{\rm pin}=H+U_j,\qquad
Z_j^{\rm pin}=\operatorname{Tr}_{\rm phys}e^{-\beta H_j^{\rm pin}},\\
\Gamma_j^{\rm pin}=\frac{e^{-\beta H_j^{\rm pin}}}{Z_j^{\rm pin}},
\qquad
\mathcal Z_{\rm pin}=\sum_jZ_j^{\rm pin},\qquad
r_j=\frac{Z_j^{\rm pin}}{\mathcal Z_{\rm pin}},\\
0\le\mathfrak D_{\rm pin}
:=D(p\Vert r)+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm pin})
\le \log C_{\rm lat}+\beta e_\epsilon
+\frac{225}{2}\beta\kappa N^2\epsilon^2,\\
C_{\rm lat}
=\left(1+\frac{\sqrt\pi}{\epsilon N\sqrt{\beta\kappa}}\right)^{45},
\qquad
0<\mathcal Z_{\rm pin}\le C_{\rm lat}Z_N^s.
\end{gathered}
\tag{3}
\]
These are the exact physical reference and recorded bound already proved in the pinned comparison. Write \(\overline U=\sum_jp_j\langle U_j\rangle_j\). All logarithm sums used there are finite before subtraction.

## Haar variance

Let \(P\) be a Haar-uniform orthogonal projection of complex rank \(n\) in \(\mathbb C^N\). For traceless Hermitian \(X\), define
\[
f_P(X)=\operatorname{Tr}(PXPX)-\frac{(\operatorname{Tr}PX)^2}{n}.
\]
It is the squared Hilbert–Schmidt norm of the traceless compression of \(X\). In particular \(0\le f_P(X)\le\operatorname{Tr}X^2\). The scalar estimate needed below is
\[
\boxed{
\mathbb E_Pf_P(X)=\alpha\operatorname{Tr}X^2,\qquad
\operatorname{Var}_P f_P(X)
\le\frac{32\alpha^2(1-x)}n(\operatorname{Tr}X^2)^2.
}
\tag{4}
\]
The expectation follows by averaging the orthogonal projector onto the embedded \(su(n)\) space in the irreducible adjoint representation of \(SU(N)\). The same law for \(P\) results from \(SU(N)\) or \(U(N)\) averaging.

Here is an explicit fourth-moment proof of the variance. For \(N\ge4\), Schur–Weyl decomposition gives
\[
\mathbb E P^{\otimes4}
=\sum_{\lambda\vdash4}
\frac{s_\lambda(1^n)}{s_\lambda(1^N)}
\frac{f^\lambda}{24}\sum_{\pi\in S_4}\chi_\lambda(\pi)V_\pi.
\tag{5}
\]
Indeed the conjugation average commutes both with \(U(N)\) and with permutations. On the \(U(N)\) factor indexed by \(\lambda\), its scalar is the ratio of the trace of \(P^{\otimes4}\) to the factor dimension, namely \(s_\lambda(1^n)/s_\lambda(1^N)\). The remaining factor in (5) is the central permutation projector. Numerator dimensions vanish when \(\lambda\) has more than \(n\) rows; no assumption \(n\ge4\) is made.

In the contraction for \(f_P(X)^2\), use extra permutations \((12)(34)\), \((12)\), and the identity, with weights \(1,-2/n,1/n^2\). Only resulting cycle types \((2,2)\) and \((4)\) survive because \(\operatorname{Tr}X=0\). The following table makes the finite contraction reproducible. Here \(s_\lambda(1^n)/s_\lambda(1^N)=h_\lambda(n)/h_\lambda(N)\); the omitted scalar in each Schur dimension cancels in this ratio.

| \(\lambda\) | \(f^\lambda\) | \(h_\lambda(z)\) | \(K_{\lambda,22}\) | \(K_{\lambda,4}\) |
| --- | ---: | --- | --- | --- |
| \((4)\) | 1 | \(z(z+1)(z+2)(z+3)\) | \(3-6/n+3/n^2\) | \(6-12/n+6/n^2\) |
| \((3,1)\) | 3 | \(z(z-1)(z+1)(z+2)\) | \(1+2/n-3/n^2\) | \(2+4/n-6/n^2\) |
| \((2,2)\) | 2 | \(z^2(z^2-1)\) | \(6+6/n^2\) | \(0\) |
| \((2,1,1)\) | 3 | \(z(z-1)(z-2)(z+1)\) | \(1-2/n-3/n^2\) | \(-2+4/n+6/n^2\) |
| \((1,1,1,1)\) | 1 | \(z(z-1)(z-2)(z-3)\) | \(3+6/n+3/n^2\) | \(-6-12/n-6/n^2\) |

Multiplying a table column by \(f^\lambda h_\lambda(n)/(24h_\lambda(N))\), summing, and subtracting \(\alpha^2\) in the \((2,2)\) column gives
\[
\begin{aligned}
\operatorname{Var}f_P(X)
&=A_{N,n}(\operatorname{Tr}X^2)^2
+B_{N,n}\operatorname{Tr}X^4,\\
A_{N,n}
&=\frac{2(N-n)(n^2-1)P_A}
{N^2n(N^2-9)(N^2-4)(N^2-1)^2},\\
B_{N,n}
&=\frac{2(N-n)(n^2-1)P_B}
{Nn(N^2-9)(N^2-4)(N^2-1)},\\
P_A
&=N^5n-3N^4n^2+6N^4-4N^3n
+6N^2n^2-15N^2+15Nn+9n^2+9,\\
P_B
&=2N^2n^2-3N^2-5Nn-3n^2-3.
\end{aligned}
\tag{6}
\]
The coefficient \(B\) is nonnegative: \(P_B\) increases with \(n\ge2\) and \(P_B|_{n=2}=5(N-3)(N+1)\). Thus \(\operatorname{Tr}X^4\le(\operatorname{Tr}X^2)^2\) bounds the variance by \((A+B)(\operatorname{Tr}X^2)^2\), regardless of the sign of \(A\).

Dropping the negative terms in \(P_A\) gives
\[
\frac{P_A}{N^5n}
\le1+\frac34+\frac38+\frac{15}{256}+\frac9{256}+\frac9{2048}
=\frac{4553}{2048}<3.
\]
Together with \(P_B\le2N^2n^2\), \((N^2-9)(N^2-4)\ge21N^4/64\), and \(n^2-1\ge3n^2/4\), this proves
\[
\frac A{\alpha^2}\le\frac{512(1-x)}{21n^2},
\qquad
\frac B{\alpha^2}\le\frac{1024(1-x)}{63n},
\qquad
\frac{A+B}{\alpha^2}
\le\frac{1792(1-x)}{63n}
<\frac{32(1-x)}n.
\tag{7}
\]
The factor \(1-x=(N-n)/N\) has been retained from (6).

The only rank pair omitted by the fourth-moment denominators is \((N,n)=(3,2)\). The already proved \(0\le f_P(X)\le\operatorname{Tr}X^2\) and its exact mean give
\[
\operatorname{Var}f_P(X)
\le\alpha(1-\alpha)(\operatorname{Tr}X^2)^2,
\qquad
\frac{1-\alpha}{\alpha}=\frac53
<\frac{32(1-x)}n=\frac{16}3.
\tag{8}
\]
This proves (4) at every allowed rank without specializing a singular rational expression.

## Gram transport

Let \(A\) be the complete embedded \(su(n)\) color space, \(B=A^\perp\), and write \(X_{I,A}\) for the traceless corner. Keep full-rank normalization for \(Q_A,Q_B\), but use rank-\(n\) normalization after natural dilation:
\[
\begin{gathered}
(Q_A)_{IJ}=\frac{\operatorname{Tr}(X_{I,A}X_{J,A})}{N},
\qquad Q=Q_A+Q_B,\\
Y_I=x^{-1/2}X_{I,A},\qquad
Q^{(n)}_{IJ}=\frac{\operatorname{Tr}(Y_IY_J)}n
=x^{-2}(Q_A)_{IJ}.
\end{gathered}
\tag{9}
\]
Polarizing (4) gives the configurationwise estimates
\[
\boxed{
\begin{aligned}
\mathbb E_{\rm Haar}\|Q_A-\alpha Q\|_{\mathrm F}^2
&\le\frac{32\alpha^2(1-x)}n(\operatorname{tr}Q)^2,\\
\mathbb E_{\rm Haar}\|Q^{(n)}-cQ\|_{\mathrm F}^2
&\le\frac{32c^2(1-x)}n(\operatorname{tr}Q)^2.
\end{aligned}
}
\tag{10}
\]
To check the constant, first rotate the nine flavor coordinates at the fixed configuration so that their Gram matrix is diagonal. The resulting Hermitian matrices are pairwise Hilbert–Schmidt orthogonal. Put \(g_P(X)=f_P(X)-\alpha\|X\|_{\mathrm{HS}}^2\) and \(K=32\alpha^2(1-x)/n\). For orthogonal \(X,Y\), rescale them inversely to have equal squared norm \(\sqrt{\|X\|^2\|Y\|^2}\), without changing their centered bilinear compression. Polarization and \((u-v)^2\le2(u^2+v^2)\) give
\[
\mathbb E\left|\operatorname{Tr}(X_AY_A)-\alpha\operatorname{Tr}(XY)\right|^2
\le K\|X\|_{\mathrm{HS}}^2\|Y\|_{\mathrm{HS}}^2.
\]
The zero-norm case is immediate. Sum this over the ordered off-diagonal flavor pairs and (4) over the diagonal entries. The total is \(K R^4\). Frobenius invariance removes the temporary flavor rotation. This introduces no additional factor from the number of flavors and requires no differentiable choice of eigenbasis.

Every branch position law is gauge invariant. Haar averaging fixes \(Q,C_j\) and gives \(\mathbb E_{\rm Haar}Q_A=\alpha Q\). Therefore the cross term between \(Q^{(n)}-cQ\) and \(Q-C_j\) vanishes exactly. Let \(\mu_j\) be the joint branch after natural corner dilation. Equation (2) and preservation of the fourth radial moment in mean give
\[
\boxed{
\sum_jp_j\operatorname{Tr}\mu_{A,j}
\|Q^{(n)}-cC_j\|_{\mathrm F}^2
\le c^2\left[
\frac{32(1-x)}n\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{225}{2}\epsilon^2\right].
}
\tag{11}
\]
This complete average includes every bin and holds at every \(N>n\), including arbitrarily small \(n/N\). It controls the averaged error from each bin's own center, without a uniform rare-branch bound or a claim of one deterministic dominant center.

For any fixed \(\kappa_A>0\), define the genuine corner multiplication pin
\[
\begin{gathered}
U^A_j=\kappa_A n^2\|Q^{(n)}-cC_j\|_{\mathrm F}^2,\qquad
\overline U_A=\sum_jp_j\operatorname{Tr}\mu_{A,j}U^A_j,\\
\boxed{
\frac{\beta\overline U_A}{d_n}
\le\frac43\beta\kappa_Ac^2
\left[\frac{32(1-x)}n\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{225}{2}\epsilon^2\right].
}
\end{gathered}
\tag{12}
\]
At either \(\epsilon=1/n\) or \(1/N\), the right side is \(O_{m,I,\kappa_A}(1/n)\), uniformly over all larger ranks.

## Separated full pin

In the original full-rank coordinates define
\[
\begin{gathered}
U_{A,j}=\frac{\kappa N^2}{\alpha}\|Q_A-\alpha C_j\|_{\mathrm F}^2,
\qquad
U_{B,j}=\frac{\kappa N^2}{1-\alpha}\|Q_B-(1-\alpha)C_j\|_{\mathrm F}^2,\\
\mathcal V_{\rm sep}:=U_{A,j}+U_{B,j}-U_j
=\frac{\kappa N^2}{\alpha(1-\alpha)}
\|Q_A-\alpha Q\|_{\mathrm F}^2\ge0.
\end{gathered}
\tag{13}
\]
The final expression is independent of \(j\). It is a pointwise identity, not an independence assumption about \(A\) and \(B\). Its averaged cost follows from (10) and Tonelli:
\[
\boxed{
\begin{aligned}
\overline{\mathcal V}_{\rm sep}
&:=\sum_jp_j\langle\mathcal V_{\rm sep}\rangle_j
\le\mathcal B_{N,n},\\
\mathcal B_{N,n}
&:=32\kappa\frac{n-n^{-1}}{1+x}
\langle(\operatorname{tr}Q)^2\rangle_\rho
\le288\kappa C_Q\frac{n-n^{-1}}{1+x}.
\end{aligned}
}
\tag{14}
\]
The exact simplification is
\(\alpha N^2(1-x)/[n(1-\alpha)]=(n-n^{-1})/(1+x)\).
Thus the cost is \(O(n)\), including for \(n=N-1\).

The separated pin does not preserve the full-singlet space as a multiplication operator. Define \(H_j^{\rm sep}\) by restricting the positive form sum \(H+U_{A,j}+U_{B,j}\) to that physical Hilbert space. The sum form is closed and densely defined: compactly supported smooth physical vectors lie in its domain. Its form ordering and heat traces obey
\[
\begin{gathered}
H_j^{\rm sep}\ge H_j^{\rm pin}\ge H
\quad\text{on the original physical space},\\
Z_j^{\rm sep}:=\operatorname{Tr}_{\rm phys}e^{-\beta H_j^{\rm sep}},
\qquad
\Gamma_j^{\rm sep}=\frac{e^{-\beta H_j^{\rm sep}}}{Z_j^{\rm sep}},
\qquad
0<Z_j^{\rm sep}\le Z_j^{\rm pin}\le Z_N^s.
\end{gathered}
\tag{15}
\]
Min–max applies because the original positive-mass form has compact resolvent; inclusion of form domains preserves compact embedding. The heat operators are injective on the physical space, so their traces are positive and their normalized densities are faithful there. This is a restricted form construction, not projection of an ambient Gibbs operator and not a tensor product of corner and boundary Gibbs states.

Set \(\mathcal Z_{\rm sep}=\sum_jZ_j^{\rm sep}\) and \(r_j^{\rm sep}=Z_j^{\rm sep}/\mathcal Z_{\rm sep}\). Equation (15) implies \(0<\mathcal Z_{\rm sep}\le\mathcal Z_{\rm pin}<\infty\). The exact recorded comparison is
\[
\boxed{
\begin{aligned}
\mathfrak D_{\rm sep}
&:=D(p\Vert r^{\rm sep})
+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm sep})\\
&=\mathfrak D_{\rm pin}
+\beta\overline{\mathcal V}_{\rm sep}
+\log\frac{\mathcal Z_{\rm sep}}{\mathcal Z_{\rm pin}}
\le\mathfrak D_{\rm pin}+\beta\mathcal B_{N,n}.
\end{aligned}
}
\tag{16}
\]
If one retains exactly the original label law \(r\) instead, one also has
\[
\boxed{
D(p\Vert r)+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm sep})
\le\mathfrak D_{\rm pin}+\beta\mathcal B_{N,n}.
}
\tag{17}
\]
The reference in (17) has blocks \(r_j\Gamma_j^{\rm sep}\); its label law is not the normalized separated heat law.

All countable terms in these formulas are finite before subtraction. The original branch energy is absolutely summable using a common lower bound, and the two added positive energies have finite sums by (2), (14). Thus
\(\sum_jp_j|\langle H_j^{\rm sep}\rangle_j|<\infty\).
The branch entropy and its average are finite. Gibbs variation and (15) give
\[
-\beta\langle H_j^{\rm sep}\rangle_j
\le \log Z_j^{\rm sep}\le\log Z_N^s,
\]
so \(\sum_jp_j|\log Z_j^{\rm sep}|<\infty\). The same is already known for \(Z_j^{\rm pin}\); finite \(H_J\) now gives finite label relative entropies. Subtracting the finite branch Gibbs identities gives (16). With the old law \(r\), the exact extra term is
\(\beta\overline{\mathcal V}_{\rm sep}+\sum_jp_j\log(Z_j^{\rm sep}/Z_j^{\rm pin})\),
which proves (17) with its retained label divergence.

## Full-rank resolution

Choose \(\epsilon=1/N\) in the same complete instrument. Define
\[
\begin{gathered}
e_0=\frac52C_R,\qquad u_0=\frac{225}{2}\kappa,\qquad
\ell_0=45\log\left(1+\sqrt{\frac{\pi}{\beta\kappa}}\right),\\
e_{1/N}\le e_0,\qquad
\sum_jp_j\langle U_j\rangle_j\le u_0,\qquad
\mathfrak D_{\rm pin}\le C_{\rm pin}:=\ell_0+\beta(e_0+u_0).
\end{gathered}
\tag{18}
\]
All three constants are uniformly bounded at fixed \(m,I,\kappa\). Equations (16)–(18) and data processing give the all-rank theorem
\[
\boxed{
\begin{aligned}
D(p\Vert r^{\rm sep})
+\sum_jp_jD\bigl(\Phi(\rho_j)\Vert\Phi(\Gamma_j^{\rm sep})\bigr)
&\le C_{\rm pin}+\beta\mathcal B_{N,n},\\
\frac{D(p\Vert r^{\rm sep})
+\sum_jp_jD\bigl(\Phi(\rho_j)\Vert\Phi(\Gamma_j^{\rm sep})\bigr)}
{d_n}
&\le\frac{C_{\rm pin}}{d_n}
+\frac{32\beta\kappa}{n(1+x)}
\langle(\operatorname{tr}Q)^2\rangle_\rho
=O_{m,I,\kappa}(n^{-1}).
\end{aligned}
}
\tag{19}
\]
Here \(\Phi\) is any fixed trace-preserving channel, including natural corner dilation followed by retention of the corner and any fixed selected part of its actual boundary. The same bounds hold with \(D(p\Vert r)\) in place of \(D(p\Vert r^{\rm sep})\), by (17). No identification of these label laws or reference marginals is made.

There is also a same-rank pressure sandwich. Let \(\Delta_N\ge0\) be the entropy gain of the forgotten phase channel and \(0\le\chi_N\le H_J\) the Holevo information of the actual bins. The finite recorded identity used in (16) is
\[
\mathfrak D_{\rm sep}
=\log\frac{\mathcal Z_{\rm sep}}{Z_N^s}
+\beta\left(e_\epsilon+\overline U+\overline{\mathcal V}_{\rm sep}\right)
-\Delta_N-(H_J-\chi_N).
\]
Its nonnegativity gives the lower bound below, while (3), (15) give the upper bound:
\[
\boxed{
-\beta(e_0+u_0+\mathcal B_{N,n})
\le\log\frac{\mathcal Z_{\rm sep}}{Z_N^s}
\le\ell_0,\qquad \epsilon=1/N.
}
\tag{20}
\]
After division by \(d\), the error is \(O_{m,I,\kappa}(n/N^2)\), uniformly over \(N>n\). This compares a complete rank-\(N\) separated-pin partition sum with the original rank-\(N\) physical partition function. It is not a comparison with a rank-\(n\) partition function.

The corner part of the separated pin has the exact natural normalization
\[
U_{A,j}
=\frac{\kappa}{c}\,n^2
\|Q^{(n)}-cC_j\|_{\mathrm F}^2,
\qquad \kappa\le\frac{\kappa}{c}\le\frac43\kappa.
\tag{21}
\]
Thus it is a genuine gauge-invariant rank-\(n\) Gram pin after dilation, with a uniformly controlled coefficient. This fact does not factor the physical reference in (15).

## Complete charged replacement

Retain the joint branch \(\mu_j\), its actual charge probabilities \(s_{\lambda|j}\), and its actual conditional multiplicity state \(\eta_{j\lambda}\) from the Gaussian construction. Its charge pinching is
\[
\mathcal P_{\rm ch}(\mu_j)
=\bigoplus_\lambda s_{\lambda|j}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\eta_{j\lambda},
\qquad
\operatorname{Tr}_B\eta_{j\lambda}=\sigma_{j\lambda},\quad
\operatorname{Tr}_A\eta_{j\lambda}=\tau_{j\lambda}.
\tag{22}
\]
The full \(\mu_j\) may retain charge coherence. It has embedded \(SU(n)\)-singlet support; its corner marginal is generally charged. Write \(L_j=\sum_\lambda s_{\lambda|j}\log d_\lambda\) and \(H_j^{\rm ch}=H(s_{\cdot|j})\).

For the corner pin \(U^A_j\) of (12), introduce canonical comparison Hamiltonians and densities
\[
\begin{gathered}
H^A_{\lambda,j}=H_{n,m,\lambda}+U^A_j,\qquad
Z^A_{\lambda,j}=\operatorname{Tr}e^{-\beta H^A_{\lambda,j}},
\qquad
\Gamma^A_{\lambda,j}=\frac{e^{-\beta H^A_{\lambda,j}}}{Z^A_{\lambda,j}},\\
Z^A_{s,j}=\operatorname{Tr}_{n\text{-singlet}}
e^{-\beta(H_{n,m}+U^A_j)},\qquad
\mathcal T^A_j=\bigoplus_\lambda s_{\lambda|j}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma^A_{\lambda,j}\otimes\tau_{j\lambda},\\
R^A_{{\rm sec},j}
=\sum_\lambda s_{\lambda|j}
D(\sigma_{j\lambda}\Vert\Gamma^A_{\lambda,j}),
\qquad
R^A_{{\rm joint},j}=D(\mu_j\Vert\mathcal T^A_j).
\end{gathered}
\tag{23}
\]
These change only the canonical corner Gibbs factors inside the existing sector and joint comparison references. They do not replace any true marginal \(\Phi(\Gamma_j^{\rm pin})\) or \(\Phi(\Gamma_j^{\rm sep})\). The original reference uses \(\Gamma_\lambda=e^{-\beta H_{n,m,\lambda}}/Z_\lambda\) and the same probabilities, carrier pair, and \(\tau_{j\lambda}\).

For fixed \(0\le\theta\le1\), independent of \(j\), define
\[
\begin{gathered}
R_{\theta,j}=(1-\theta)R_{{\rm sec},j}+\theta R_{{\rm joint},j},
\qquad
R^A_{\theta,j}=(1-\theta)R^A_{{\rm sec},j}+\theta R^A_{{\rm joint},j},\\
a_\lambda=\log Z_\lambda-\log d_\lambda-\log Z_n^s,\qquad
a^A_{\lambda,j}=\log Z^A_{\lambda,j}-\log d_\lambda-\log Z^A_{s,j},\\
\mathcal C_{\theta,j}
=\langle a_\lambda\rangle_j+2(1-\theta)L_j
-R_{\theta,j}-\theta H_j^{\rm ch},\\
\mathcal C^A_{\theta,j}
=\langle a^A_{\lambda,j}\rangle_j+2(1-\theta)L_j
-R^A_{\theta,j}-\theta H_j^{\rm ch}.
\end{gathered}
\tag{24}
\]
Both relative-entropy changes are the same finite quantity:
\[
R^A_{\bullet,j}-R_{\bullet,j}
=\beta\operatorname{Tr}\mu_{A,j}U^A_j
+\sum_\lambda s_{\lambda|j}\log\frac{Z^A_{\lambda,j}}{Z_\lambda},
\qquad \bullet\in\{\mathrm{sec},\mathrm{joint}\}.
\tag{25}
\]
The joint boundary modular term cancels within that bin, since its actual \(\tau_{j\lambda}\) is fixed during this reference change. The two weights in \(R_\theta\) sum to one. Substituting the heat and relative-entropy changes together cancels every charged partition logarithm and gives
\[
\boxed{
\mathcal C_{\theta,j}
=\mathcal C^A_{\theta,j}
+\beta\operatorname{Tr}\mu_{A,j}U^A_j
+\log\frac{Z^A_{s,j}}{Z_n^s}
\le\mathcal C^A_{\theta,j}
+\beta\operatorname{Tr}\mu_{A,j}U^A_j.
}
\tag{26}
\]
Min–max for the positive corner pin supplies the last sign. The nonpositive singlet-heat correction may be retained.

Here are the required support and countable checks. The corner pin is gauge invariant and nonnegative, so every occupied multiplicity Gibbs density in (23) is faithful. Positivity of each actual charge block implies support in the corresponding \(\tau_{j\lambda}\) support. The same assertion for the coherent full \(\mu_j\) follows by testing the complementary projection. Hence \(\mu_j\) is supported in \(\mathcal T^A_j\).

The averaged new corner energy is finite by (12) and the completed corner energy identity. A common ambient lower bound controls the absolute sector-energy sum. Sector Gibbs variation and the ambient heat trace then make
\(\sum_{j,\lambda}p_js_{\lambda|j}|\log Z^A_{\lambda,j}|<\infty\).
The original conditional boundary and corner entropy sums are finite; thus the new joint cross entropy is finite and summable before subtraction of the global entropy. For the remaining singlet logarithm, take a fixed-frequency invariant Gaussian singlet trial state with the full fermion vacuum. Its energy is \(O_{m,I}(n^2)\) and its normalized Gram second moment is \(O(1)\), uniformly in rank. Gibbs variation gives
\[
-\log Z^A_{s,j}
\le C_{m,I,\kappa_A}n^2(1+\|C_j\|^2).
\]
The actual center second moment is finite and uniformly bounded at both resolutions used here, and \(Z^A_{s,j}\le Z_n^s\). This proves absolute summability of the new singlet logarithm and justifies the finite average of (25)–(26).

Finally, (12) supplies the explicit all-rank charged comparison
\[
\boxed{
\begin{aligned}
\frac1{d_n}\sum_jp_j\mathcal C_{\theta,j}
&\le\frac1{d_n}\sum_jp_j\mathcal C^A_{\theta,j}\\
&\quad+\frac43\beta\kappa_Ac^2
\left[\frac{32(1-x)}n\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{225}{2}\epsilon^2\right].
\end{aligned}
}
\tag{27}
\]
At \(\epsilon=1/n\) or \(1/N\), this is \(O(1/n)\) after normalization, uniformly over every \(N>n\). The original charge law, carrier, charge coherence, and each conditional boundary are retained. The other terms of the full rank comparison can remain beside this inequality.

## Scope

The new bound removes the extra coupling introduced by the quadratic Gram pin at subleading normalized cost and permits the complete charged canonical-pin replacement. At resolution \(1/N\), both variants of the true recorded separated-reference comparison have uniform \(O(1/n)\) corner-normalized divergence, while the same-rank separated partition sum satisfies (20). All constants are fixed-mass.

The original quartic and Yukawa interactions, full physical Gauss constraint, and their true mean force remain coupled. The reference marginal in (19) is not a canonical lower-rank Gibbs state from (23). Relating those references at the required leading scale, together with the retained overlap and interaction terms, remains unproved. The finer instrument has \(H_J=O(\log N)\); the companion [fine pinned rank comparison](fine-pinned-rank-comparison.md) proves its separate one-sided \(O(1/n)\) transfer and retains the true-pinned modular difference. This does not substitute the finer record entropy into the earlier sharper absolute transfer bound. No full-sequence pressure, energy, mass-removal, or low-temperature conclusion follows from this note.
