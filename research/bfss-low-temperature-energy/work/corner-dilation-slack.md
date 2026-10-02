# Corner dilation slack

Optimizing the physical scale of an actual Gibbs corner gives an explicit lower bound on its charged-sector relative entropy. The optimizer is unique, and the energy gain has two-sided certificates involving only existing Gibbs moments. This improves the comparison that discards the sector relative entropy. When the complete sector term is retained, the joint rank defect is exactly unchanged. At fixed positive mass, the optimized gain is bounded by a rank-independent constant times the square of the deleted rank fraction and \(N^2\), so scalar dilation does not remove the first-order interaction defect.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The proof uses the exact corner coefficients of [Corner coupling flow](corner-coupling-flow.md), the actual Gibbs moment bound of [Interacting rank control](interacting-rank-control.md), and the retained sector and overlap terms of [Gibbs corner relative entropy](gibbs-corner-relative-entropy.md) and [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md). All bosonic and fermionic modes, the prescribed mass and inverse temperature, and the charged multiplicity denominator are retained. All twenty-two equations, their domain and finiteness arguments, and the scope statement pass the [independent review](corner-dilation-slack-review.md).

## Actual corner

Fix \(m>0\), a compact interval \(I\Subset(0,\infty)\), and the actual rank-\(N\) physical Gibbs state \(\rho_N\) at \(\beta\in I\). For \(N>n\ge2\), set

\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
x=\frac nN,\qquad h=1-x,\qquad
\alpha=\frac{d_n}{d},\qquad
\gamma=\frac{n(n-1)}{N(N-1)}.
\tag{1}
\]

Write \(T,V,F,\mathsf M,E\) for the expectations of the prescribed kinetic, quartic, Yukawa, mass, and complete Hamiltonian terms in \(\rho_N\). The mass expectation \(\mathsf M\) is not a matrix rank. Let \(W=\langle W_N\rangle_{\rho_N}\), where the nonnegative additional quartic is

\[
\begin{aligned}
W_N&=\frac{N^2\mathcal G_N-4V_N}{2(N^2-4)}\ge0,\\
\mathcal G_N(X)
&=\sum_{I,J}\left[
\operatorname{Tr}X_I^2\operatorname{Tr}X_J^2
-(\operatorname{Tr}X_IX_J)^2\right].
\end{aligned}
\tag{2}
\]

The denominator is nonzero since \(N\ge3\). The source state obeys

\[
F\le0,\qquad
2T=4V+F+2\mathsf M,\qquad
E=3V+\frac32F+2\mathsf M\ge0,
\qquad
T+V+\mathsf M+W+|F|\le C d,
\tag{3}
\]

with \(C=C_{m,I}<\infty\) independent of both ranks. Bosonic inversion \(X\mapsto-X\), with the fermions unchanged, reverses \(F_N\) and preserves the other terms and the singlet space. Gibbs variation under this inversion gives \(F\le0\). Variation under a scalar coordinate dilation gives the virial identity: the entropy is unchanged, and the finite energy \(T r^{-2}+V r^4+Fr+\mathsf M r^2\) has its minimum at \(r=1\). This argument requires neither an unbounded-generator commutator nor differentiation of a heat trace. Write \(R^2=\sum_I\operatorname{Tr}X_I^2\). The moment bound in (3) follows from the established occupation, energy, and fourth-radius bounds; \(0\le\mathcal G_N\le R^4\) and the pointwise linear bound on \(F_N\) supply the last two terms. Its constant is not asserted uniform as \(m\downarrow0\).

Apply the natural corner dilation \(A\mapsto x^{-1/2}A\) after taking the complete corner marginal, and denote the resulting state by \(\widehat\rho_A\). For an additional scalar dilation \(U_r\), whose output position is \(rA\), put \(\widehat\rho_A(r)=U_r\widehat\rho_AU_r^*\). The exact Haar coefficients give

\[
\begin{aligned}
V_x&=xV+hW,\\
\operatorname{Tr}\widehat\rho_A(r)H_{n,m}
&=\alpha q_x(r),\\
q_x(r)&=T r^{-2}+V_x r^4+\sqrt{x}Fr+\mathsf M r^2,
\qquad r>0.
\end{aligned}
\tag{4}
\]

Every term is finite for every fixed \(r>0\). Dilation preserves the Hamiltonian form domain needed for this expectation because each finite kinetic or polynomial expectation acquires only the indicated finite scalar factor. It commutes with \(SU(n)\), so it preserves the charge probabilities, carrier dimensions, and all multiplicity entropies. The source Gibbs state remains unchanged.

## Nonlinear gain

Define

\[
P_x=T+V_x+\mathsf M,\qquad
\mathcal J_x=q_x'(1)
=h\left[4(W-V)-\frac{F}{1+\sqrt{x}}\right].
\tag{5}
\]

The exact derivatives are

\[
\begin{aligned}
q_x'(r)&=-2Tr^{-3}+4V_xr^3+\sqrt{x}F+2\mathsf M r,\\
q_x''(r)&=6Tr^{-4}+12V_xr^2+2\mathsf M\ge2\mathsf M>0.
\end{aligned}
\tag{6}
\]

Both \(T\) and \(\mathsf M\) are strictly positive for a normalized state on the bosonic \(L^2\) space. The derivative tends to \(-\infty\) at zero and to \(+\infty\) at infinity. Thus \(q_x\) has one finite global minimizer \(r_x>0\), determined by \(q_x'(r_x)=0\). Set

\[
G_x=q_x(1)-q_x(r_x)\ge0.
\tag{7}
\]

The following certificate holds for every rank ratio in (1):

\[
\boxed{
\frac{\mathcal J_x^2}{38P_x}
\le G_x\le\frac{\mathcal J_x^2}{4\mathsf M},
\qquad
|r_x-1|\le\frac{|\mathcal J_x|}{2\mathsf M}.
}
\tag{8}
\]

For the lower bound, source singlet positivity of the massless Hamiltonian, tested on the dilation with scale \(x^{1/6}\), gives

\[
T+xV+\sqrt{x}F\ge0.
\quad\text{Consequently}\quad
0\le-\sqrt{x}F\le T+V_x,
\qquad
-3P_x\le\mathcal J_x\le4P_x.
\tag{9}
\]

This uses positivity only on the original rank-\(N\) physical space, not a positivity assertion for a charged rank-\(n\) Hamiltonian. On \(3/4\le r\le5/4\), equation (6) gives \(q_x''(r)\le19P_x\), because the three coefficients are bounded by \(512/27\), \(75/4\), and \(2\). The trial scale \(r_*=1-\mathcal J_x/(19P_x)\) lies in that interval. Taylor's upper bound therefore yields

\[
q_x(r_*)
\le q_x(1)-\frac{\mathcal J_x^2}{38P_x}.
\tag{10}
\]

The upper bound in (8) follows from global strong convexity:

\[
q_x(r)\ge q_x(1)+\mathcal J_x(r-1)
+\mathsf M(r-1)^2
\ge q_x(1)-\frac{\mathcal J_x^2}{4\mathsf M}.
\tag{11}
\]

Integrating \(q_x''\ge2\mathsf M\) between \(1\) and \(r_x\) proves the displacement bound. In particular, \(G_x=0\) exactly when \(\mathcal J_x=0\).

## Sector entropy

Decompose the dilated corner and its further dilation as

\[
\begin{aligned}
\widehat\rho_A(r)
&=\bigoplus_\lambda p_\lambda
\frac{1_{V_\lambda}}{d_\lambda}\otimes\sigma_\lambda(r),\\
\Gamma_\lambda
&=\frac{e^{-\beta H_{n,m,\lambda}}}
{Z^{\mathrm{mult}}_{n,m,\lambda}},\qquad
R_{\mathrm{sec}}(r)
=\sum_\lambda p_\lambda
D(\sigma_\lambda(r)\Vert\Gamma_\lambda).
\end{aligned}
\tag{12}
\]

These quantities are finite. Indeed, the finite corner entropy is the sum of the nonnegative charge-label, carrier, and multiplicity entropy contributions. For every fixed \(r\), the finite corner form energy and a common lower bound of the ambient Hamiltonian imply \(\sum p_\lambda|E_\lambda(r)|<\infty\) by Tonelli, after shifting that lower bound. The sector Gibbs inequality and the finite ambient heat trace imply

\[
-\beta E_\lambda(r)
\le\log Z^{\mathrm{mult}}_{n,m,\lambda}
\le\log Z^{\mathrm{ambient}}_{n,m}.
\tag{13}
\]

Hence the logarithms are absolutely integrable under \(p_\lambda\). Every occupied multiplicity state has finite entropy and finite form energy. Expanding and summing its Gibbs identity is therefore legitimate, with no subtraction of infinite terms. As both its entropy and \(p_\lambda\) are unchanged by dilation,

\[
\boxed{
\begin{aligned}
R_{\mathrm{sec}}(r)-R_{\mathrm{sec}}(1)
&=\beta\alpha\,[q_x(r)-q_x(1)],\\
R_{\mathrm{sec}}(1)
&\ge\beta\alpha G_x
\ge\frac{\beta\alpha\mathcal J_x^2}{38P_x},\\
R_{\mathrm{sec}}^*
&:=R_{\mathrm{sec}}(r_x)
=R_{\mathrm{sec}}(1)-\beta\alpha G_x\ge0.
\end{aligned}
}
\tag{14}
\]

This is a nonlinear actual-Gibbs lower bound on the sector slack. It uses neither a charge cutoff nor a change of reference temperature or mass.

To state its effect on the complete comparison, use the unchanged quantities of the entropy-gap source:

\[
\begin{aligned}
a_\lambda&=\log\frac{Z^{\mathrm{mult}}_{n,m,\lambda}}
{d_\lambda Z^s_{n,m}},\qquad
L_A=\sum_\lambda p_\lambda\log d_\lambda,\\
J_{\mathrm{ov}}&=J_E+J_C,\qquad
\mathcal A_{N,n}
=\frac{\sum_\lambda p_\lambda a_\lambda+2L_A}{d_n}
-\frac{J_{\mathrm{ov}}}{\gamma d}.
\end{aligned}
\tag{15}
\]

The overlap gaps \(J_E,J_C\ge0\) are computed from the original rank-\(N\) state and its overlapping corners. No global state is altered in this optimization. Equation (14) gives the exact identity

\[
\boxed{
\begin{aligned}
\mathcal K_{N,n}
&=\mathcal A_{N,n}
+\frac{\beta[q_x(1)-E]}d
-\frac{R_{\mathrm{sec}}(1)}{d_n}\\
&=\mathcal A_{N,n}
+\frac{\beta[q_x(r_x)-E]}d
-\frac{R_{\mathrm{sec}}^*}{d_n}\\
&\le\mathcal A_{N,n}
+\frac{\beta[q_x(r_x)-E]}d.
\end{aligned}
}
\tag{16}
\]

The unchanged pressure identity is \(\Pi_N-\Pi_n=\mathcal K_{N,n}+e_{N,n}\), with the established uniform \(e_{N,n}=O_{m,I}(1/n)\). Thus the upper comparison that drops the sector term improves by exactly \(\beta G_x/d\). The complete retained defect itself does not change: the energy improvement and the decrease in sector relative entropy cancel with the exact factor \(\alpha=d_n/d\). Carrier entropy, the multiplicity denominator, and both overlap gaps remain present.

## Explicit energy comparison

Virial substitution in (4) gives, for every \(r>0\),

\[
\begin{aligned}
q_x(r)
={}&(r^{-1}-\sqrt{x}r^2)^2V
+\frac{r^{-2}+2\sqrt{x}r}{3}E\\
&+\frac{r^{-2}+3r^2-4\sqrt{x}r}{3}\mathsf M
+h r^4W.
\end{aligned}
\tag{17}
\]

All four coefficients are nonnegative. For the mass coefficient, use \(1+3r^4-4r^3=(r-1)^2(3r^2+2r+1)\) and \(\sqrt{x}\le1\). The coefficient of \(E\) is at least \(x^{1/3}\). At the scale \(r=x^{-1/6}\), the \(V\) coefficient vanishes exactly, retaining the favorable kinetic factor \(x^{1/3}\). Therefore

\[
\begin{aligned}
q_x(r_x)&\ge x^{1/3}E,\\
q_x(r_x)&\le
x^{1/3}E+(x^{-1/3}-x^{1/3})\mathsf M
+h x^{-2/3}W.
\end{aligned}
\tag{18}
\]

A second explicit choice is useful when \(V_x\), and in particular its \(hW\) contribution, is large. The actual Gibbs expectation \(V>0\), so \(V_x>0\). Taking \(r=(T/(2V_x))^{1/6}\) gives

\[
\boxed{
q_x(r_x)\le
\frac{3}{2^{2/3}}T^{2/3}V_x^{1/3}
+\mathsf M\left(\frac{T}{2V_x}\right)^{1/3}
+\sqrt{x}F\left(\frac{T}{2V_x}\right)^{1/6}.
}
\tag{19}
\]

Strict positivity of \(V\) follows, for example, because its nonzero polynomial multiplication potential is positive off a proper algebraic subset of configuration space. The state has nonzero \(L^2\) support and finite positive-temperature Gibbs weights. One can take the minimum of (19), the upper value in (18), and \(q_x(1)\) in the relaxed comparison (16). The bound in (19) replaces linear dependence on a large \(V_x\) by \(V_x^{1/3}\), at fixed other displayed moments, and retains the favorable negative Yukawa term. Under the established moment bounds these trial energies can still be of order \(d\); no vanishing normalized remainder follows.

## Uniform rank expansion

There is an all-ratio quadratic bound on the optimization gain. For every auxiliary oscillator frequency \(\omega>0\), the same source kinetic and radius operators satisfy

\[
T+\frac{\omega^2}{m^2}\mathsf M
\ge\frac{9\omega d}{2}.
\quad\text{Thus}\quad
T\mathsf M\ge\left(\frac{9md}{4}\right)^2,
\qquad
\mathsf M\ge\frac{81m^2}{16C}d.
\tag{20}
\]

The last step uses \(T\le Cd\). Also (3) and (5) give \(|\mathcal J_x|\le4Chd\). Substitution in (8) proves

\[
\boxed{
0\le G_x\le\frac{64C^3}{81m^2}h^2d,
\qquad
|r_x-1|\le\frac{32C^2}{81m^2}h.
}
\tag{21}
\]

These estimates hold for every \(N>n\ge2\), with no assumption that the ranks are already close. Finally, the virial identity gives the exact expansion

\[
\boxed{
\begin{aligned}
q_x(r_x)-E
&=h\left(W-\frac E3+\frac{2\mathsf M}{3}\right)
+\frac{h^2(-F)}{2(1+\sqrt{x})^2}-G_x,\\
-\frac{64C^3}{81m^2}h^2d
&\le q_x(r_x)-E
-h\left(W-\frac E3+\frac{2\mathsf M}{3}\right)
\le\frac C2h^2d.
\end{aligned}
}
\tag{22}
\]

Consequently the first-order actual energy coefficient \(W-E/3+2\mathsf M/3\) survives the fully optimized scalar dilation. This is a uniform estimate using the existing Gibbs moments, rather than a formal derivative in matrix rank. Its quadratic constant depends on the fixed mass and is not a mass-removal bound.

## Scope

The nonlinear lower bound (14), the all-ratio certificates (8), and the explicit optimized comparison (16), (18)–(19) quantify a genuine part of the sector slack in the actual interacting corner. They improve a variational relaxation that had discarded that slack. Equations (16) and (22) also identify the limitation: full retention leaves the joint defect invariant, and scalar rescaling alone does not cancel its first-order energy contribution. The remaining optimized sector relative entropy, carrier entropy, charged heat ratio, and conditional overlap gaps have not been jointly bounded by a quantity that vanishes after normalization. No full-sequence pressure theorem, mass-removal limit, or low-temperature coefficient is asserted.
