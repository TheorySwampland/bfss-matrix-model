# Homogeneous polar carrier obstruction

Degree alone does not bound the annihilator or creator commutators of the polar isometry of a homogeneous matrix multiplier. An injective degree-one multiplier on two bosonic modes and an \(L\)-dimensional carrier gives annihilator-column expectation tending to \(2L-1\), and both creator-column and creator-row norm squared at least \(L-o(1)\). The example includes every Gram normalization through exact finite-dimensional polar decompositions.

This is a counterexample for general carrier-valued homogeneous multipliers. It is not a scalar multiplier, not a covariant BFSS frame, and not a statement about the original interaction or actual Gibbs transport. Averaging this particular annihilator witness over the normalized carrier trace removes its growth. The scalar inequality and a useful actual-state estimate for the [creation polar screen](creation-polar-screen29.md) remain open.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and creation-polar source were read. Lacia found the carrier family and the reducing block; the same existing heat-insertion collaborator independently checked the full Fock-space reduction, polar limit, creator calculation, and carrier average. That collaborator performed the [sole complete source review](homogeneous-polar-carrier-obstruction-review34.md), and the root investigator separately read the complete source and checked every derivation. This is shared development followed by complete verification, not blind independent discovery.

## Operator and domain

Let \(\mathcal F=\mathcal F_B(\mathbb C^2)\), with normalized occupation vectors \(|n_1,n_2\rangle\) and standard annihilators \(a_1,a_2\). All operators below act on \(\mathcal F\otimes\mathbb C^L\), where \(L\ge2\). Write \(e_1,\ldots,e_L\) for the carrier basis, and let \(J e_1=0\), \(J e_j=e_{j-1}\) for \(j\ge2\). For \(\kappa>0\), set

\[
M_\kappa=a_1^\dagger\otimes I_L
             +\kappa a_2^\dagger\otimes J,
\qquad
Q=a_1^\dagger a_1+a_2^\dagger a_2,
\qquad
[Q,M_\kappa]=M_\kappa .
\tag{1}
\]

The holomorphic symbol is \(z_1 I_L+\kappa z_2J\), whose determinant is \(z_1^L\). If \(M_\kappa f=0\) for a vector-valued polynomial, invertibility on \(z_1\ne0\) and the polynomial identity principle imply \(f=0\). Hence the restriction \(M_{\kappa,n}\) from number \(n\) to number \(n+1\) is injective. Define its full normalized polar map by

\[
R_{\kappa,n}=(M_{\kappa,n}^*M_{\kappa,n})^{1/2}>0,
\qquad
U_{\kappa,n}=M_{\kappa,n}R_{\kappa,n}^{-1},
\qquad
U_\kappa=\bigoplus_{n\ge0}U_{\kappa,n}.
\tag{2}
\]

Thus \(U_\kappa^*U_\kappa=I\) and \([Q,U_\kappa]=U_\kappa\). No uniform bound on \(R_{\kappa,n}^{-1}\) is required. The algebraic finite-number space is preserved by \(U_\kappa\), \(U_\kappa^*\), and all commutators below. Every calculation is on this common core and involves only finitely many exact number blocks. In particular there is no artificial oscillator cutoff.

Put

\[
B_i=[a_i,U_\kappa],
\qquad C_i=[a_i^\dagger,U_\kappa],
\qquad
K_{\rm a}=\sum_{i=1}^2 B_i^*B_i,
\qquad
K_{\rm c}=\sum_{i=1}^2 C_i^*C_i,
\qquad
\widetilde K_{\rm c}=\sum_{i=1}^2 C_iC_i^*.
\tag{3}
\]

These are positive quadratic forms on that core. A claimed bounded operator inequality would in particular hold there.

## Reducing block

For every integer \(1\le r\le L\), define source and target vectors

\[
f_j^{(r)}=|j-1,r-j\rangle\otimes e_j,
\qquad
g_j^{(r)}=|j,r-j\rangle\otimes e_j,
\qquad 1\le j\le r .
\tag{4}
\]

The source number is \(r-1\), and the target number is \(r\). Direct creation and annihilation give

\[
\begin{aligned}
M_\kappa f_j^{(r)}
 &=\sqrt j\,g_j^{(r)}
   +\kappa\sqrt{r-j+1}\,g_{j-1}^{(r)},\\
M_\kappa^*g_j^{(r)}
 &=\sqrt j\,f_j^{(r)}
   +\kappa\sqrt{r-j}\,f_{j+1}^{(r)} .
\end{aligned}
\tag{5}
\]

The first extra term is absent at \(j=1\), and the second at \(j=r\). Therefore the two \(r\)-dimensional spans reduce the multiplier and its adjoint as a pair; the source span reduces \(M_\kappa^*M_\kappa\). In these bases its matrix is the square upper-bidiagonal matrix

\[
(A_{\kappa,r})_{jj}=\sqrt j,\qquad
(A_{\kappa,r})_{j,j+1}=\kappa\sqrt{r-j},
\qquad
\det A_{\kappa,r}=\sqrt{r!}>0 .
\tag{6}
\]

Consequently the restriction of the full \(U_\kappa\) is exactly \(A_{\kappa,r}(A_{\kappa,r}^*A_{\kappa,r})^{-1/2}\).

For fixed \(r\), \(A_{\kappa,r}/\kappa\) tends to the weighted backward shift with kernel spanned by the first source basis vector. The polar columns \(2,\ldots,r\) therefore converge to target columns \(1,\ldots,r-1\). One direct justification is to take a convergent subsequence of the unitary polar matrices: its limit \(W\) obeys \(W|S|=S\), where \(S=\lim A_{\kappa,r}/\kappa\). This fixes those \(r-1\) columns. Unitarity fixes the remaining column up to phase, and determinant \(+1\) fixes that phase. All subsequential limits agree, giving

\[
\lim_{\kappa\to\infty}U_\kappa f_1^{(r)}
   =(-1)^{r-1}g_r^{(r)},
\qquad
\lim_{\kappa\to\infty}U_\kappa f_j^{(r)}
   =g_{j-1}^{(r)}
   \quad(2\le j\le r).
\tag{7}
\]

These limits are finite-block norm limits, not an assertion of global operator-norm convergence.

## Commutator growth

Take \(f=f_1^{(L)}=|0,L-1\rangle\otimes e_1\) and \(w=f_1^{(L-1)}=|0,L-2\rangle\otimes e_1\). They are normalized, \(a_1f=0\), and \(a_2f=\sqrt{L-1}\,w\). Equation (7), on the two exact blocks \(r=L,L-1\), yields

\[
\begin{aligned}
B_1f&\longrightarrow
 (-1)^{L-1}\sqrt L\,|L-1,0\rangle\otimes e_L,\\
B_2f&\longrightarrow
 -(-1)^{L-2}\sqrt{L-1}\,|L-1,0\rangle\otimes e_{L-1},\\
\langle f,K_{\rm a}f\rangle&\longrightarrow 2L-1 .
\end{aligned}
\tag{8}
\]

For the creator in the second mode, the two limiting terms have different carrier components:

\[
\begin{aligned}
C_2w
&=a_2^\dagger U_\kappa w-\sqrt{L-1}\,U_\kappa f\\
&\longrightarrow
 (-1)^{L-2}|L-1,1\rangle\otimes e_{L-1}
 -(-1)^{L-1}\sqrt{L-1}\,|L,0\rangle\otimes e_L,\\
\|C_2w\|^2&\longrightarrow L .
\end{aligned}
\tag{9}
\]

Hence the creator column has expectation at least \(L-o(1)\) on \(w\). The literal creator row also has norm at least \(L-o(1)\): for each \(\kappa\) with \(C_2w\ne0\), use the normalized finite-number target vector \(v=C_2w/\|C_2w\|\). Then

\[
\langle v,\widetilde K_{\rm c}v\rangle
\ge\|C_2^*v\|^2
\ge|\langle w,C_2^*v\rangle|^2
=\|C_2w\|^2 .
\tag{10}
\]

Given any proposed constant independent of carrier dimension and coefficients, first choose \(L\) large and then finite \(\kappa\) large. Equations (8)–(10) violate the corresponding bound by that constant times the homogeneous degree \(D=1\). This uses finite parameters and core vectors, so no limiting singular multiplier is needed as a counterexample.

The row and column distinction remains relevant in general. Creation invariance of the range of a holomorphic multiplier gives \(C_i=U_\kappa B_i^*U_\kappa\). Thus an annihilator-column bound would imply the literal creator-row bound. It does not by itself imply the creator-column bound needed for a coordinate-gradient estimate; (9) tests that column directly.

## Carrier average and scope

The exceptional carrier vector in (8) does not establish a growing normalized carrier average. Let \(b=|0,L-1\rangle\), and keep this same bosonic vector for every carrier. For \(j\ge2\), the leading multiplier \(a_2^\dagger\otimes J\) is injective on the carrier-\(j\) subspace. Finite-block polar convergence gives \(U_\kappa(|n_1,n_2\rangle\otimes e_j)\to|n_1,n_2+1\rangle\otimes e_{j-1}\). Applying this to \(b\) and \(a_2b\) shows

\[
\begin{aligned}
\langle b\otimes e_j,K_{\rm a}(b\otimes e_j)\rangle
 &\longrightarrow(\sqrt L-\sqrt{L-1})^2
 \quad(j\ge2),\\
\frac1L\sum_{j=1}^L
 \langle b\otimes e_j,K_{\rm a}(b\otimes e_j)\rangle
 &\longrightarrow
 \frac{2L-1}{L}
 +\frac{L-1}{L}(\sqrt L-\sqrt{L-1})^2
 \le2 .
\end{aligned}
\tag{11}
\]

The last inequality follows from \((L-1)(\sqrt L-\sqrt{L-1})^2\le1\). Equation (11) only evaluates this witness and this coefficient limit. It neither proves a general normalized-trace inequality nor controls a correlated physical or Gibbs input.

The counterfamily rules out a coefficient- and carrier-dimension-independent extension of a scalar degree bound to all homogeneous matrix multipliers. It leaves the scalar polar inequality unresolved. It also leaves open estimates using the specific covariant word rows, actual charge weights, and the signed original \(V_N+F_N\) in the BFSS construction. No unrestricted charged heat comparison, complete rank-defect estimate, or prescribed BFSS limit follows from this calculation.
