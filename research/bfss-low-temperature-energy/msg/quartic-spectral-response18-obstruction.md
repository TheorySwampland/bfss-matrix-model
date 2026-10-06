# Quartic spectral hierarchy and obstruction

The nonlinear one-flavor hierarchy does not yet close. The fermion variation can be absorbed into the positive mass term with an \(O(N^2)\) remainder at degrees three, five, and seven, and the quantum corrections have a favorable sign. The unresolved quantity is an actual-Gibbs weighted kinetic stress or its excess over the favorable quartic force. An invariant phase construction below proves that a proposed absorbable stress estimate cannot follow from the established scalar moment exponents as an inequality for arbitrary physical singlets.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [physical separated pin](../work/physical-separated-pin.md), its [review](../work/physical-separated-pin-review.md), and the previous single-trace [task](single-trace-moment-task18.md), [response](single-trace-moment-response18.md), and [review](single-trace-moment-review18.md). The existing cubic Ward theorem is an input. The complete higher-degree [Ward derivation](quartic-spectral-response18-ward.md) was also read, including its certified regularized physical flow, quantum-correction domination, and monotone kinetic limit. This note independently checks the algebraic coefficients and derives the actual-Gibbs hierarchy without cyclically tracing an unbounded commutator. It also independently reviews all twenty-six equations of the [spectral response and Schatten bound](quartic-spectral-response18-schatten.md).

## Hierarchy

Let \(q=2p-1\), with \(p=2,3,4\), and define
\[
A_{2p}=\sum_{I=1}^9\operatorname{Tr}X_I^{2p},\qquad
f_{q,I}=P_0X_I^q,\qquad
\mathscr K_q=\frac1N\sum_{I,a,b}p_I^a(Df_{q,X_I})_{ab}p_I^b,
\]
\[
B_q=\delta_{f_q}V,\qquad
\mathscr F_q=\delta_{f_q}F,\qquad
\mathscr C_q=\frac1{4N}\Delta\operatorname{div}f_q,\qquad
\mathscr E_q=\mathscr K_q-B_q.
\tag{1}
\]
Here \(F\) is the full Yukawa multiplication operator, while \(B_q\) and \(\mathscr C_q\) are scalar multipliers. Monotonicity of the scalar odd power gives a positive divided-difference Jacobian and hence \(\mathscr K_q\ge0\). Diagonalizing the varied matrix also gives
\[
B_q=N\sum_{I,J}\operatorname{ReTr}
\bigl([X_I,X_J]^*[X_I^q,X_J]\bigr)\ge0,
\qquad
0\le B_q\le4qR^{q-1}V.
\tag{2}
\]
The final bound uses \((a^q-b^q)/(a-b)\le q\max(|a|,|b|)^{q-1}\), rather than an operator-monotonicity assertion. The projected scalar contributes to neither the quartic force nor the mass derivative; \(\delta_{f_q}M=Nm^2A_{q+1}\).

For one traceless Hermitian matrix, write \(t_j=\operatorname{Tr}X^j\), \(t_0=N\), and \(t_1=0\). Traceless completeness gives
\[
\Delta t_j=j\left[\sum_{r=0}^{j-2}t_rt_{j-2-r}
-\frac{j-1}{N}t_{j-2}\right],\qquad
\nabla t_j\cdot\nabla t_l
=jl\left(t_{j+l-2}-\frac{t_{j-1}t_{l-1}}N\right).
\tag{3}
\]
Since \(f_q\) is the gradient of \(t_{q+1}/(q+1)\), direct application of (3) yields the following complete nine-flavor corrections:
\[
\begin{aligned}
\mathscr C_3
&=\frac{9(2N^2-3)(N^2-1)}{2N^2},\\
\mathscr C_5
&=\left(5N-\frac{15}{N}+\frac{15}{N^3}\right)A_2,\\
\mathscr C_7
&=\left(7N-\frac{49}{2N}+\frac{105}{2N^3}\right)A_4
+\left(7-\frac{21}{N^2}\right)
\sum_I(\operatorname{Tr}X_I^2)^2.
\end{aligned}
\tag{4}
\]
All coefficients are positive for \(N\ge2\). In particular,
\[
0\le\mathscr C_3\le9N^2,\qquad
0\le\mathscr C_5\le5NA_2,\qquad
0\le\mathscr C_7\le14NA_4,
\tag{5}
\]
where \((\operatorname{Tr}X^2)^2\le N\operatorname{Tr}X^4\). These formulas and signs were independently checked a second time.

## Fermion absorption

The checked full-CAR one-direction norm is \(8\sum_{a<b}|y_a-y_b|\). For ordered eigenvalues \(x_a\) of \(X_I\), put \(w_a=2a-N-1\) and \(S_{q+1}(N)=\sum_a|w_a|^{q+1}\). Since \(q\) is odd,
\[
\|F_I(P_0X_I^q)\|
=8\sum_a w_ax_a^q
\le8S_{q+1}(N)^{1/(q+1)}
(\operatorname{Tr}X_I^{q+1})^{q/(q+1)}.
\tag{6}
\]
Equality in this one-direction estimate is attained by \(x_a=cw_a\), so its coefficient is sharp. Hölder over the nine flavors and convex midpoint quadrature give
\[
\|\mathscr F_q\|
\le8\,9^{1/(q+1)}S_{q+1}(N)^{1/(q+1)}A_{q+1}^{q/(q+1)},
\qquad
S_{q+1}(N)\le\frac{N^{q+2}}{q+2}.
\tag{7}
\]
Optimizing \(ba^{q/(q+1)}-\varepsilon Nm^2a\) for \(a\ge0\) therefore proves
\[
\|\mathscr F_q\|
\le\varepsilon Nm^2A_{q+1}
+c_q\varepsilon^{-q}m^{-2q}N^2,
\qquad
c_3=\frac{3888}{5},\quad
c_5=\frac{12800000}{567},\quad
c_7=823543.
\tag{8}
\]
All sixteen adjoint Majoranas remain present. The constants are uniform in rank at fixed positive mass, and no uniformity as \(m\downarrow0\) is asserted. Joint sharpness over the nine gamma directions is not required or claimed.

## Actual-state requirement

On the invariant compact core the exact identity is
\[
i[H,A_{f_q}]
=\mathscr K_q-\mathscr C_q-B_q-Nm^2A_{q+1}-\mathscr F_q.
\tag{9}
\]
Equation (9) alone does not justify a thermal trace. The [Ward derivation](quartic-spectral-response18-ward.md), equations (18)–(24), supplies the complete equivariant regularization and actual-Gibbs passage. Its globally Lipschitz fields preserve the physical form domain; the uniform third-derivative estimate gives a polynomial dominator for the quantum correction, while monotone convergence proves finiteness of the limiting kinetic form before removing the cutoff. This gives the exact relation
\[
\langle\mathscr E_q\rangle_\rho
=Nm^2\langle A_{q+1}\rangle_\rho
+\langle\mathscr F_q\rangle_\rho
+\langle\mathscr C_q\rangle_\rho.
\tag{10}
\]
Consequently, for \(0<\varepsilon<1\),
\[
\begin{aligned}
(1-\varepsilon)Nm^2\langle A_{q+1}\rangle
+\langle\mathscr C_q\rangle-C_{q,\varepsilon,m}N^2
&\le\langle\mathscr E_q\rangle,\\
\langle\mathscr E_q\rangle
&\le(1+\varepsilon)Nm^2\langle A_{q+1}\rangle
+\langle\mathscr C_q\rangle+C_{q,\varepsilon,m}N^2.
\end{aligned}
\tag{11}
\]
Every expectation in (10)–(11) refers to the original full-singlet Gibbs state. These are implications of its genuine Ward identity, not identities for arbitrary invariant states.

The established radial and mixed-potential scales give only
\[
\langle A_{2p}\rangle=O(N^p),\qquad
\langle B_{2p-1}\rangle=O(N^{p+1}),\qquad
\langle\mathscr K_{2p-1}\rangle=O(N^{p+1}),
\tag{12}
\]
where the final estimate follows from the actual Ward identity (10), together with (8) and (4). In particular the old kinetic scales are \(N^3,N^4,N^5\), respectively. The \(q=7\) correction is only \(O(N^3)\) under the old fourth moment. Thus (11) gives the useful equivalence
\[
\boxed{\quad
\langle\mathscr E_7\rangle_\rho\le C N^3
\quad\Longleftrightarrow\quad
\langle A_8\rangle_\rho=O(N^2),
\quad}
\tag{13}
\]
with constants allowed to depend on fixed mass and temperature interval. The reverse implication uses (5); the forward implication uses \(\mathscr C_7\ge0\).

One possible stronger closure would be a genuine thermal estimate
\[
\langle\mathscr E_{2p-1}\rangle_\rho
\le\theta Nm^2\langle A_{2p}\rangle_\rho
+C N\langle A_{2p-2}\rangle_\rho+C N^2,
\qquad \theta<1,
\tag{14}
\]
for \(p=2,3,4\). Choose \(\varepsilon<1-\theta\) in (11) and discard the favorable correction. Dividing by \(N\) gives
\[
\langle A_{2p}\rangle_\rho
\le C'\langle A_{2p-2}\rangle_\rho+C'N.
\tag{15}
\]
Starting with \(\langle A_2\rangle=O(N)\), this would prove the natural \(O(N)\) bounds through \(A_8\). Equation (14) is an unproved thermal input. The favorable force sign and fermion absorption do not establish it.

## Fifth-degree distinction

The sharp bridge reviewed below needs only \(\langle B_5\rangle=O(N^3)\). The \(q=5\) Ward identity and (8) imply
\[
\langle B_5\rangle+(1-\varepsilon)Nm^2\langle A_6\rangle
\le\langle\mathscr K_5\rangle+C_{\varepsilon,m}N^2.
\tag{16}
\]
Thus an actual \(\langle\mathscr K_5\rangle=O(N^3)\) estimate would suffice. An upper bound of the same order on \(\mathscr E_5=\mathscr K_5-B_5\) only controls \(A_6\); it does not control the force that has been subtracted.

This distinction already has a concrete position-space diagnostic. Set
\[
D=\operatorname{diag}(1,-1,0,\ldots),\qquad B=E_{12}+E_{21},\qquad
X_1=N^{1/3}D,\quad X_2=N^{1/6}B,\quad X_I=0\ (I\ge3).
\tag{17}
\]
The two nonzero matrices anticommute on their two-dimensional support. Direct calculation gives
\[
\begin{aligned}
R^2&=2(N^{2/3}+N^{1/3}),& V&=4N^2,\\
A_6&=2(N^2+N),&
B_5&=8(N^{10/3}+N^{8/3}).
\end{aligned}
\tag{18}
\]
For example \(\|[X_1,X_2]\|_{\rm HS}^2=8N\), while \(X_1^5=N^{4/3}X_1\) and \(X_2^5=N^{2/3}X_2\), which fixes the coefficient in \(B_5\). This configuration meets \(A_6=O(N^2)\), \(R^8=O(N^4)\), and \(V^2=O(N^4)\), but its \(B_5/N^3\) diverges. It demonstrates the nonimplication between these scalar moment statements; it does not estimate a Gibbs probability or refute a Gibbs-only bound.

## Physical phase obstruction

Use the normalized real Schwartz amplitude \(a_N=\sqrt{p_N}\) from the [checked Gaussian-orbit spike](quartic-corner-spike18.md), with its full invariant Fock vacuum. Thus its mean configuration has \(\mu_1=\sqrt N\operatorname{diag}(1,0,-1,0,\ldots)\). For any fixed real \(c\), define
\[
\Psi_{N,c}=e^{icNR^2}a_N\otimes\Omega_{\rm F}.
\tag{19}
\]
The phase is smooth and invariant; it preserves singlet support, Schwartz regularity, and the prescribed operator domain. Every multiplication expectation, including \(A_{2p},B_q\), and the Yukawa variation, is unchanged. Convexity of the Schatten power and Gaussian radial moments give, for \(p=2,3,4\),
\[
2N^p\le\langle A_{2p}\rangle_{\Psi_{N,c}}\le C_pN^p,
\qquad
\langle A_{2p-2}\rangle_{\Psi_{N,c}}=O(N^{p-1}).
\tag{20}
\]
The lower bound follows by averaging \(\operatorname{Tr}(\mu_1+\eta_1)^{2p}\) and using \(\operatorname{Tr}\mu_1^{2p}=2N^p\).

The kinetic change is exact. In real coordinates \(x\),
\[
p(e^{icNR^2}a_N)=e^{icNR^2}(2cNxa_N-i\nabla a_N).
\]
The Jacobian \(Df_q\) is real symmetric and \(a_N\) is real, so the two cross terms cancel pointwise. Homogeneity gives \(Df_{q,X}(X)=qP_0X^q\), and therefore
\[
\boxed{\quad
\langle\mathscr K_q\rangle_{\Psi_{N,c}}
=\langle\mathscr K_q\rangle_{\Psi_{N,0}}
+4c^2qN\langle A_{q+1}\rangle_{\Psi_{N,0}}.
\quad}
\tag{21}
\]
This is a form calculation on explicit Schwartz vectors, with no Gibbs assumption.

The phase also preserves the established spectral second-moment exponent. Put \(D_b=9(N^2-1)\). Direct differentiation gives
\[
T(e^{icNR^2}a_N)=e^{icNR^2}
\left(Ta_N-2icx\cdot\nabla a_N-icD_ba_N+2c^2NR^2a_N\right).
\tag{22}
\]
The posterior score of the orbit mixture gives
\[
\|x\cdot\nabla a_N\|_2^2
\le\frac{N^2}{4}\mathbb E(\|X\|^2\|\eta\|^2),
\qquad
\mathbb E(\|X\|^2\|\eta\|^2)
=(4N+2)\frac{D_b}{N}+\frac{D_b(D_b+2)}{N^2}=O(N^2).
\tag{23}
\]
Together with the previously checked \(\|Ta_N\|_2=O(N^2)\) and \(\langle R^4\rangle=O(N^2)\), this makes every term in (22) have norm \(O_c(N^2)\). The multiplication terms of \(H\) are unchanged. Hence
\[
\langle H^2\rangle_{\Psi_{N,c}}=O_{c,m}(N^4),\qquad
\langle V^2\rangle_{\Psi_{N,c}}=O(N^4),\qquad
\langle R^{2j}\rangle_{\Psi_{N,c}}=O_j(N^j)
\tag{24}
\]
for every fixed \(j\). The force-square scale is likewise unchanged.

By (2), Cauchy–Schwarz, and (24), for \(q=2p-1\) there is a fixed \(b_q\) such that
\[
\langle B_q\rangle_{\Psi_{N,c}}
\le b_qN^{p+1}.
\tag{25}
\]
Using \(\mathscr K_q\ge0\), (20), and (21) gives
\[
\langle\mathscr E_q\rangle_{\Psi_{N,c}}
\ge\left(4c^2q-\frac{b_q}{2}\right)
N\langle A_{2p}\rangle_{\Psi_{N,c}}.
\tag{26}
\]
For any fixed \(\theta<1\) and \(m>0\), choose fixed \(c\) with \(4c^2q-b_q/2>\theta m^2\). One choice can handle all three values of \(q\). The excess over the first term on the right side of the proposed bound (14) then has order \(N^{p+1}\), whereas its remaining terms are \(O_C(N^p)\). Thus every fixed finite \(C\) fails eventually on this family.

This rules out a state-universal version of (14) based only on the displayed scalar rank exponents. The numerical energy-moment constants may depend on \(c\); a claim restricted to a numerical energy budget excluding this phase family is not addressed. These vectors are not thermal. In particular they do not satisfy the stationary relation (10), and this argument does not contradict a genuine Gibbs-specific stress estimate. The phase computation, its energy-domain bound, and this quantifier distinction were independently checked.

## Sharp bridge review

All twenty-six equations of the [Schatten source](quartic-spectral-response18-schatten.md) pass this independent algebraic and scope review. The decisive chain is
\[
\operatorname{Tr}K_0^2\le\operatorname{Tr}K^2
\le288NB_5\le9216N^2A_8.
\tag{27}
\]
Here is an independent verification of the noncommuting step. For one unordered pair let \(C=[X,Y]\), \(D=iC\), \(S=X^2+Y^2\), and \(T_X=\operatorname{Tr}(C^*CX^4)\), with \(T_Y\) analogous. The pair response is \(N(-C^2+XCY-YCX)\). Hilbert–Schmidt Cauchy–Schwarz bounds each mixed product squared by \((T_X+T_Y)/2\). Positivity of \((X\pm iY)^*(X\pm iY)\) implies \(-S\le D\le S\). In a basis diagonalizing \(D\),
\[
\operatorname{Tr}D^4
\le\sum_a d_a^2(S^2)_{aa}
=\operatorname{Tr}(D^2S^2)
\le2\operatorname{Tr}(D^2(X^4+Y^4))
=2(T_X+T_Y).
\tag{28}
\]
The first step uses \(|d_a|\le S_{aa}\) and \(S_{aa}^2\le(S^2)_{aa}\); the last inequality uses \(S^2\le2(X^4+Y^4)\). No Loewner inequality has been squared. The triangle inequality gives the pair-response square at most \(8N^2(T_X+T_Y)\).

The scalar identity
\[
\frac{x^5-y^5}{x-y}
=\frac{x^4+y^4}{2}+\frac{(x+y)^2(x^2+y^2)}2
\]
shows that the two ordered \(B_5\) terms dominate \(N(T_X+T_Y)\). Cauchy–Schwarz over the 36 unordered pairs gives \(288\). Schatten Hölder on each of the four degree-eight trace words, followed by weighted Young over the eight other flavors, gives \(B_5\le32NA_8\); hence the final coefficient \(9216\). The alternative direct Schatten calculation in the source gives the same constant.

Nine traceless Hermitian Clifford generators on a 16-dimensional block attain every uncentered inequality. Embedding that fixed block in rank \(N\) gives the ratios \(288(1-16/N)\) and \(9216(1-16/N)\) for the centered response. The stated uniform optimality therefore passes as well. These are algebraic configurations, with no asserted thermal weight.

The source's prior-moment audit is correct: old scalar moments give only \(\langle B_5\rangle=O(N^4)\), while its desired \(O(N^3)\) bound is new. Its degree-five current, divergence, core commutator, and stress consequence agree with (4), (8), (9), and (16) above. The separate Ward derivation now discharges the analytic-passage condition in its equation (26); the required stress power gain remains unproved. The lower-order bridge, the higher-order moment route, and the phase obstruction all preserve the original gauge-singlet theory. None supplies the missing actual-Gibbs kinetic estimate or a potential-pin factorization.

## Independent check

The parent investigator read this complete note and independently passed all twenty-eight equations and their surrounding scope statements, including the exact phase increment, conjugated kinetic operator, posterior moment bound, higher-degree constants, and the diagnostic (17)–(18). A separate checker independently verified the divergence/current coefficients and every step of the phase obstruction. This author additionally read the complete companion Ward source and checked its equations (18)–(24): the regularized derivative formulas, positive and increasing divided differences, physical form-domain preservation, uniform quantum-correction bound, and monotone kinetic passage are valid. The actual Ward hierarchy is established; the proposed closing estimate (14), the fifth-degree stress improvement, and the eighth single-trace moment gain remain open.
