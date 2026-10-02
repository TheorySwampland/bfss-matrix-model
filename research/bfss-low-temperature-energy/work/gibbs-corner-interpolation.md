# Gibbs corner interpolation

The retained corner relative entropy does not acquire the needed comparison from the usual Gibbs interpolation or data-processing inequalities. On the original full-singlet space, the exact corner interaction flow defines a stable interpolation for positive parameter. Its Gibbs relative entropy appears with a positive sign in the physical energy defect. The secant inequality therefore supplies a lower bound on that defect. The negative interpolation parameter that would supply the opposite secant is unavailable: its singlet form is unbounded below.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [degree weighted comparison](degree-weighted-rank-comparison.md), and [corner coupling flow](corner-coupling-flow.md) were read. This note studies the actual regulated singlet Gibbs state and the same corner channel as those sources. It changes neither the physical Hamiltonian nor the requested trace in its conclusions. Interpolating Hamiltonians are explicit comparison operators. The complementary [relative entropy identity](gibbs-corner-relative-entropy.md) and [entropy gap decomposition](gibbs-corner-entropy-gap.md) retain all terms discarded by the earlier comparison. The [independent review](gibbs-corner-interpolation-review.md) checks every numbered equation and the domain arguments.

## Stable interpolation

Fix \(m,\beta>0\) and \(N>n\ge2\). Put

\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
\alpha=\frac{d_n}{d},\qquad x=\frac nN,\qquad
H_0=H_{N,m}=T_N+M_N+V_N+F_N.
\tag{1}
\]

The larger rank satisfies \(N\ge3\), so the nonnegative bracket-kernel quartic from the coupling-flow source is well defined:

\[
W_N=\frac{N^2G_N-4V_N}{2(N^2-4)}\ge0,
\qquad
K_x=(1-x)(W_N-V_N)+(\sqrt{x}-1)F_N.
\tag{2}
\]

In the notation of the degree weighted comparison, \(K_x=(1-x)\mathcal D_{N,x}\). Consider the affine family

\[
\begin{aligned}
H_t&=H_0+tK_x\\
&=T_N+M_N+[1-t(1-x)]V_N
+[1-t(1-\sqrt{x})]F_N+t(1-x)W_N,
\qquad 0\le t\le1.
\end{aligned}
\tag{3}
\]

Each operator is defined by its lower-bounded closed form on the original full-singlet space. For \(t>0\), the form domain includes the integrability of \(W_N\); it need not equal the domain at \(t=0\). The quartic coefficients in (3) are nonnegative, and the coefficient of \(V_N\) is at least \(x>0\). More precisely, if \(v_t=1-t(1-x)\) and \(\xi_t=1-t(1-\sqrt{x})\), then \(v_t-\xi_t^2=t(1-t)(1-\sqrt{x})^2\ge0\). Scaling the interaction part in the [supercharge square identity](operator-audit.md#positivity) gives \(T_N+\xi_tF_N+\xi_t^2V_N\ge0\), hence \(H_t\ge M_N\). For the heat trace, the additional fixed-rank estimate \(\|F_N(X)\|\le c_N|X|\) and the positive mass term give, uniformly in \(t\in[0,1]\), a lower bound by a positive confining oscillator minus a finite constant. Thus the full-singlet heat trace is finite and strictly positive. Write

\[
Z_t=\operatorname{Tr}_{\rm singlet}e^{-\beta H_t},
\qquad f(t)=\log Z_t,
\qquad \rho_t=Z_t^{-1}e^{-\beta H_t}.
\tag{4}
\]

The established fourth radial moment of the actual state \(\rho_0\) gives finite \(\langle W_N\rangle_{\rho_0}\), since \(G_N\le r^4\). Together with the separate kinetic, quartic, mass, and Yukawa estimates, it gives finite \(\operatorname{Tr}(\rho_0H_t)\) for every \(t\in[0,1]\). Every \(\rho_t\) has support equal to the full original singlet Hilbert space. The Gibbs logarithm identity is therefore legitimate and gives

\[
\boxed{
D(\rho_0\Vert\rho_t)
=\beta t\langle K_x\rangle_{\rho_0}+f(t)-f(0)<\infty.
}
\tag{5}
\]

No differentiability of \(H_t\), common operator domain, or second Gibbs moment of \(W_N\) is needed for (5). It follows directly from \(\log\rho_t=-\beta H_t-f(t)\), interpreted through the finite form expectations just stated.

## Direction of the bound

Relative entropy in (5) is nonnegative. Equivalently, the Gibbs variational principle evaluated at the actual input \(\rho_0\) gives

\[
f(t)\ge f(0)-\beta t\langle K_x\rangle_{\rho_0},
\qquad
\beta\langle K_x\rangle_{\rho_0}
\ge\frac{f(0)-f(t)}t\quad(0<t\le1).
\tag{6}
\]

The logarithmic heat trace is convex on this stable interval. For a domain-safe proof, take the Gibbs variational supremum over finite-rank density matrices whose vectors lie in the invariant compactly supported smooth core. This core is a form core for every displayed polynomial Schrödinger form, and such finite-rank states approximate the variational supremum. Each trial free entropy is affine in \(t\), so their supremum is convex without requiring equal full form domains. Its secant in (6) bounds the physical interaction defect from below. In the exact rank comparison that defect has a positive sign, so (6) is not the upper bound needed to remove it.

At the endpoint the exact statement is

\[
\beta\langle K_x\rangle_{\rho_0}
=f(0)-f(1)+D(\rho_0\Vert\rho_1).
\tag{7}
\]

The last term cannot be discarded in an upper estimate. Nor is a stable comparison on the other side of \(t=0\) supplied by this family. Indeed, every \(t<0\) gives a negative coefficient of \(W_N\). The coupling-flow source constructs smooth physical singlets with \(\langle F_N\rangle=0\), \(\langle W_N\rangle-\langle V_N\rangle=d\), and \(\langle V_N\rangle\to0\) as their fixed positive noise parameter tends to zero. For a suitable member of that family, the quartic expectation in \(H_t\) is strictly negative. A subsequent common coordinate dilation makes its energy tend to \(-\infty\). Thus

\[
\inf_{\substack{\psi\ {\rm physical}\ \|\psi\|=1}}
\langle\psi,H_t\psi\rangle=-\infty
\quad(t<0),
\qquad
Z_t\text{ is not a finite lower-bounded Gibbs partition function.}
\tag{8}
\]

This is an obstruction to this particular reverse interpolation at the actual physical endpoint. It is not a negative conclusion about the existence of the physical pressure limit.

## Corner data processing

Let \(\mathcal C_{N,n}\) be partial trace to the complete color corner followed by the bosonic dilation \(x^{-1/2}\). It is a trace-preserving quantum channel, with the identity action on all corner fermions. Define

\[
\eta_t=\mathcal C_{N,n}(\rho_t),\qquad
\tau_n=\frac{e^{-\beta H^{\rm amb}_{n,m}}}{Z^{\rm amb}_{n,m}},\qquad
D_A=D(\eta_0\Vert\tau_n).
\tag{9}
\]

The actual corner has finite entropy and finite physical energy, so \(D_A<\infty\). Data processing and (5) give finite \(D(\eta_0\Vert\eta_t)\) and the nonnegative loss

\[
L_t=D(\rho_0\Vert\rho_t)-D(\eta_0\Vert\eta_t)\ge0.
\tag{10}
\]

The reference \(\eta_t\) is a marginal of a full interacting singlet Gibbs state. No result here identifies it with \(\tau_n\), or with any prescribed charged-sector Gibbs mixture. Introduce a finite reference-change remainder by a difference of relative entropies:

\[
J_t=D_A-D(\eta_0\Vert\eta_t).
\tag{11}
\]

Defining \(J_t\) this way requires no separate integrability of \(\log\eta_t-\log\tau_n\). A formal logarithmic expression for that difference is not being used. Neither data processing nor Gibbs variationality assigns a sign to \(J_t\).

At \(t=1\), (7), (10), and (11) give the exact residual

\[
\boxed{
\beta\langle K_x\rangle_{\rho_0}-\alpha^{-1}D_A
=f(0)-f(1)+L_1
-(\alpha^{-1}-1)D_A-J_1.
}
\tag{12}
\]

The sign supplied by data processing is \(L_1\ge0\). This again does not bound the right side from above. Even a hypothetical identity \(\eta_1=\tau_n\) would only give \(J_1=0\), leaving the loss \(L_1\) without an upper estimate. An independent bound on the channel loss, the reference change, or their combination with the entropy gap is necessary.

## Actual pressure identity

Put \(S_A=S(\eta_0)\), \(S_N=S(\rho_0)\), and define the signed entropy difference and the rank-\(n\) gauge projection cost

\[
g_{N,n}=\alpha^{-1}S_A-S_N,
\qquad
C_n=\log\frac{Z^{\rm amb}_{n,m}}{Z^s_{n,m}}\ge0,
\qquad
\Pi_r=\frac{\log Z^s_{r,m}}{r^2-1}.
\tag{13}
\]

The exact dilated-corner energy identity and the definition of \(D_A\) give

\[
\begin{aligned}
d(\Pi_N-\Pi_n)
&=\alpha^{-1}(C_n-D_A)
+\beta\langle K_x\rangle_{\rho_0}-g_{N,n}\\
&=\alpha^{-1}C_n+f(0)-f(1)+L_1
-(\alpha^{-1}-1)D_A-J_1-g_{N,n}.
\end{aligned}
\tag{14}
\]

The overlap entropy argument controls \(g_{N,n}\) from below by a remainder whose normalized size is at most \(\Lambda/n\). The exact entropy-gap source refines it into explicit nonnegative terms. Equations (12)–(14) identify the additional quantities that a Gibbs-specific argument would have to estimate. They do not claim that an unknown interacting marginal is a Gibbs state for the isolated corner Hamiltonian.

The interpolation therefore gives a precise finite-rank reformulation, and rules out two unjustified shortcuts: discarding its positive Gibbs relative entropy in an upper bound, or using an unavailable negative-parameter Gibbs state. It supplies no upper bound on \(L_1-J_1-g_{N,n}\) of the required size.

## Information inequality test

A finite Gibbs example isolates the limitation of these information inequalities. This paragraph is a test of a proposed inference, not a BFSS comparison or a counterexample to the prescribed pressure. It shows that Gibbs optimality, exact channel energy, entropy subadditivity, and data processing alone do not force the desired compensation, even when both relevant output states equal the isolated Gibbs reference.

Set \(\beta=1\), \(\alpha=1/2\), and take two qubits with the channel \(\mathcal C(\rho)=[\operatorname{Tr}_A\rho+\operatorname{Tr}_B\rho]/2\), identifying the two one-qubit spaces. Let

\[
\begin{aligned}
h&=\operatorname{diag}(0,\log3),
&H_1&=h\otimes1+1\otimes h,\\
H_0&=\operatorname{diag}\!\left(0,\log\frac{17}{7},\log\frac{17}{7},\log17\right),
&\rho_0&=\frac1{32}\operatorname{diag}(17,7,7,1).
\end{aligned}
\tag{15}
\]

Every Hamiltonian in (15) is nonnegative and has lowest eigenvalue zero. The displayed \(\rho_0\) is exactly its ordinary Gibbs state. The exact energy and entropy comparisons hold for every density matrix:

\[
\mathcal C^*h=\alpha H_1,
\qquad
S(\rho)\le S(\rho_A)+S(\rho_B)
\le2S(\mathcal C\rho).
\tag{16}
\]

The second inequality uses entropy concavity. Both marginals of \(\rho_0\) equal \(\gamma=e^{-h}/\operatorname{Tr}e^{-h}=\operatorname{diag}(3/4,1/4)\). The Gibbs state \(\rho_1\) of \(H_1\) is \(\gamma\otimes\gamma\), so \(\mathcal C\rho_0=\mathcal C\rho_1=\gamma\). Consequently both corner relative entropies in (11) vanish. Nevertheless, putting \(K=H_1-H_0\) and \(g=2S(\gamma)-S(\rho_0)=I(A:B)_{\rho_0}\), one has

\[
\begin{aligned}
\langle K\rangle_{\rho_0}
&=\frac{16\log3+14\log7-15\log17}{32}>0,\\
\langle K\rangle_{\rho_0}-g
&=\log\frac{\operatorname{Tr}e^{-H_0}}
{(\operatorname{Tr}e^{-h})^2}
=\log\frac{18}{17}>0.
\end{aligned}
\tag{17}
\]

The exact entropy gap has already been retained in the second line. The remaining positive term is not caused by an additive energy shift or by using a nongibbs trial state. Taking \(r\) independent copies, with the sum Hamiltonians and the analogous channel averaging the two complete \(r\)-qubit marginals, preserves (16) and gives

\[
\langle K^{(r)}\rangle_{\rho_0^{\otimes r}}
-\left[2S(\gamma^{\otimes r})-S(\rho_0^{\otimes r})\right]
=r\log\frac{18}{17}.
\tag{18}
\]

Thus the available abstract inequalities permit an extensive positive residual even in actual Gibbs states with exactly thermal corner marginals. BFSS-specific structure must supply any further compensation. The explicit gaps and relative entropies above state where such an additional estimate is needed; full-sequence pressure uniqueness remains unresolved.
