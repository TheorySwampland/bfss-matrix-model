# Quartic response Ward identity

The original physical Gibbs state obeys exact scalar-force and radius-weighted force Ward identities. Compact gauge-equivariant flows justify both identities, including their kinetic stress and quantum correction. The available mixed moments make every term finite but give only the existing force orders \(N^4\) and \(N^5\). A one-power improvement is equivalent to the corresponding improvement of the thermal kinetic stress. The weighted force criterion is sufficient for the quartic corner response target; its necessity for that target is not claimed.

This note uses the full [entry](../ENTRY.md), [problem](../input/problem.md), [quartic corner moment](quartic-corner-moment18.md), and [corner variance derivation](quartic-corner-variance-derivation18.md). The general flow formula agrees with the earlier [single-trace stress response](single-trace-stress-response18.md) and [cubic current calculation](single-trace-current-response18.md). The argument below supplies its cutoff passage for the present polynomial vector fields.

## Setting

Fix \(m>0\), \(N\ge2\), and \(\beta\in I\Subset(0,\infty)\). All expectations are in the actual original Gibbs state on the full prescribed physical singlet space. Set

\[
d=N^2-1,\qquad D=9d,\qquad s=R^2=\sum_I\operatorname{Tr}X_I^2,
\qquad \rho=Z^{-1}e^{-\beta H},
\]
\[
H=-\frac{\Delta}{2N}+V+M+F,\qquad
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,\qquad
M=\frac{Nm^2}{2}s,\qquad C_N=\frac{32d}{m^2}.
\tag{1}
\]

The coordinate metric is \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), and the \(I,J\) sum is ordered. Write \(p=-i\nabla\), and identify the tuple \(X\) with its vector of \(D\) real coordinates. The potential \(F(X)\) is the complete original matrix-valued Yukawa multiplication operator, linear in the tuple \(X\). The established inputs are

\[
\begin{gathered}
H\ge M,\qquad H\ge T+V+M/2-C_N,\qquad
\|F(Z)\|\le\sqrt{32Nd}\,\|Z\|,\\
\langle s^pV^q\rangle=O_{p,q,m,I}(N^{p+2q}),\qquad
\langle H^r\rangle=O_{r,m,I}(N^{2r}).
\end{gathered}
\tag{2}
\]

The norm bound holds for every traceless Hermitian tuple \(Z\) on the complete fermion space, before the physical restriction. It may therefore be evaluated at \(Z=\nabla V(X)\). The moment statement is for every fixed nonnegative integer pair \(p,q\), and every fixed positive integer \(r\). Its eigenvector envelope and radial multiplier lemma will also be used. The shift \(C_N\) is of order \(N^2\).

Define finite quantities, whose integrability will be justified below, by

\[
\begin{aligned}
B_0&=\langle\|\nabla V\|^2\rangle,&
B_1&=\langle s\|\nabla V\|^2\rangle,\\
S_0&=\frac1N\langle p_\mu(\operatorname{Hess}V)_{\mu\nu}p_\nu\rangle,&
S_1&=\frac1N\langle p_\mu A_{\mu\nu}p_\nu\rangle,\\
A&=s\operatorname{Hess}V+X\otimes\nabla V+\nabla V\otimes X.
\end{aligned}
\tag{3}
\]

The stress expectations are quadratic-form integrals of the indicated real symmetric coefficient matrices against the gradients of an eigenbasis, followed by Gibbs averaging. They do not assert positivity of those coefficient matrices.

## Differential calculation

For a real Hermitian traceless tangent tuple \(Z\), direct differentiation gives

\[
\begin{aligned}
\nabla_I V&=N\sum_J[X_J,[X_J,X_I]],\qquad X\cdot\nabla V=4V,\\
D^2V_X[Z,Z]
&=\frac N2\sum_{I,J}\|[Z_I,X_J]+[X_I,Z_J]\|_{\rm HS}^2\\
&\quad+N\sum_{I,J}\operatorname{Re}
\langle[X_I,X_J],[Z_I,Z_J]\rangle_{\rm HS}.
\end{aligned}
\tag{4}
\]

For Hermitian \(A\), diagonalization proves \(\|[A,B]\|_{\rm HS}\le\sqrt2\|A\|_{\rm HS}\|B\|_{\rm HS}\): every squared eigenvalue difference is at most \(2\operatorname{Tr}A^2\). Thus the two Hessian terms in (4) are bounded in absolute value by \(4Ns\|Z\|^2\) and \(2Ns\|Z\|^2\). Also \(\|\operatorname{ad}_{X_J}^2\|\le2\|X_J\|_{\rm HS}^2\). Consequently

\[
\|\operatorname{Hess}V\|\le6Ns,\qquad
\|\nabla V\|\le2NR^3,\qquad
\|A\|\le10Ns^2.
\tag{5}
\]

The scalar Laplacian has an exact color trace. The \(I,I\) Hessian block is \(N\sum_{J\ne I}\operatorname{ad}_{X_J}^2\), and the trace of \(\operatorname{ad}_Y^2\) on traceless Hermitian matrices is \(2N\operatorname{Tr}Y^2\). Each \(J\) occurs eight times, so

\[
\Delta V=16N^2s,\qquad
\Delta^2V=32DN^2=288N^2d,\qquad
\Delta\operatorname{div}(s\nabla V)=64N^2(D+4)s.
\tag{6}
\]

Indeed \(\operatorname{div}(s\nabla V)=16N^2s^2+8V\), and \(\Delta s^2=4(D+2)s\). For the cutoff proof it is useful to retain the complete radial formula: for any smooth scalar function \(a\),

\[
\begin{aligned}
\operatorname{sym}D(a(s)\nabla V)
&=a(s)\operatorname{Hess}V
+a'(s)(X\otimes\nabla V+\nabla V\otimes X),\\
\Delta\operatorname{div}(a(s)\nabla V)
&=16N^2\bigl[2Da+(2D+16)sa'+4s^2a''\bigr]\\
&\quad+16V\bigl[(D+8)a''+2sa'''\bigr].
\end{aligned}
\tag{7}
\]

## Weighted derivative

Let \(H\psi=E\psi\) be a normalized physical eigenvector, put \(\mu_j=\langle s^j\rangle_\psi\), and define \(P_j(\psi)=\int s^j|\nabla\psi|^2\). All fermion components are included. The radial multiplier lemma proves \(R^j\psi\in\mathcal Q(H)\) for every nonnegative integer \(j\). The distributional product rule then proves \(R^j\nabla\psi\in L^2\), because both \(\nabla(R^j\psi)\) and \((\nabla R^j)\psi\) are in \(L^2\). Thus \(P_j\) is finite before any integration by parts with that weight.

Test the weak eigenvalue equation against \(\chi(s/L^2)^2s^j\psi\), where \(\chi\) is smooth, one on \([0,1]\), and zero on \([4,\infty)\). This is a bounded gauge-invariant multiplier preserving the form domain. Compact integration by parts followed by dominated convergence gives

\[
\begin{aligned}
P_j(\psi)
&=2N\bigl[E\mu_j-\langle s^j(V+M+F)\rangle_\psi\bigr]
+j(D+2j-2)\mu_{j-1}\\
&\le2N(E+C_N)\mu_j+j(D+2j-2)\mu_{j-1}.
\end{aligned}
\tag{8}
\]

For \(j=0\) the last term is omitted. For \(j\ge1\), the cutoff Laplacian is bounded by a fixed-\(N,j\) multiple of \(s^{j-1}\) and converges to \(2j(D+2j-2)s^{j-1}\). The potential term is absolutely integrable by the mixed hierarchy and \(|F|\le M/2+C_N\). The \(j=0\) derivative error tends to zero separately. These facts justify every limit in (8).

The eigenvector estimate in the moment note is \(\mu_j\le B_jN^{-j}(E+C_N+1)^j\), with \(B_j\) depending only on \(j,m\). Combining this with the spectral moments in (2) yields

\[
\mathcal P_j:=\sum_\ell
\frac{e^{-\beta E_\ell}}Z P_j(\psi_\ell)
=O_{j,m,I}(N^{j+3}).
\tag{9}
\]

This statement includes the required Gibbs domination for the kinetic cutoff tails. It is a bound on weighted gradients, rather than a product of separate mean kinetic and radial energies.

## Physical Ward passage

For a smooth compactly supported gauge-equivariant vector field \(Y\), let \(\Phi_t\) be its complete flow. The half-density pullback \(U_t\psi=(\det D\Phi_t)^{1/2}\psi\circ\Phi_t\), acting trivially on fermions, commutes with the total gauge action and preserves the prescribed physical space. At fixed field it preserves \(\mathcal Q(H)\): derivatives and Jacobians are bounded, and potential differences are supported in a compact configuration set. The energy of \(U_t\rho U_t^*\) is differentiable, with a derivative bounded by a fixed-field multiple of \(T+1\). Its entropy equals that of \(\rho\), so the Gibbs variational principle makes the derivative of its energy vanish at zero.

Differentiation of the kinetic form gives the compact Ward identity

\[
\left\langle
\frac1N p_\mu(\operatorname{sym}DY)_{\mu\nu}p_\nu
-\frac1{4N}\Delta\operatorname{div}Y
-Y\cdot\nabla(V+M+F)
\right\rangle=0.
\tag{10}
\]

In particular this is a statement on the full physical Gibbs state. No individual noninvariant coordinate is used as a physical variation.

Apply (10) to \(Y_L=\chi(s/L^2)\nabla V\) and to \(Y_L=s\chi(s/L^2)\nabla V\). Formula (7) gives stress envelopes \(c_{N,\chi}s\) and \(c_{N,\chi}s^2\), respectively, with constants independent of \(L\); (9) dominates the corresponding quadratic forms. The quantum terms have envelopes constant in \(X\) and \(c_{N,\chi}s\), respectively. To see this also for the terms containing cutoff derivatives, use \(V\le Ns^2/2\) and \(s\asymp L^2\) on their support. The extra stress and quantum terms vanish pointwise as \(L\to\infty\) and are dominated by these envelopes.

The potential variations are dominated by \(\|\nabla V\|^2\le16NsV\), its additional \(s\) weight, the known mixed moments, and the linear norm bound for \(F\). Dominated convergence therefore removes every cutoff in the actual Gibbs expectation and proves

\[
\boxed{
\begin{aligned}
B_0+4Nm^2\langle V\rangle+\langle F(\nabla V)\rangle
&=S_0-72Nd,\\
B_1+4Nm^2\langle sV\rangle+\langle sF(\nabla V)\rangle
&=S_1-16N(D+4)\langle s\rangle.
\end{aligned}}
\tag{11}
\]

For comparison with the double-commutator formulation, on a compact smooth core,

\[
A_Y=\tfrac12(Y\cdot p+p\cdot Y),\qquad
i[H,A_Y]=\frac1N p_\mu(\operatorname{sym}DY)_{\mu\nu}p_\nu
-\frac1{4N}\Delta\operatorname{div}Y-Y\cdot\nabla(V+M+F),
\]
\[
A_{\nabla V}=Ni[H,V],\qquad
i[H,A_{\nabla V}]=-N[H,[H,V]].
\tag{12}
\]

Equation (11) is the rigorously defined Gibbs version of this core calculation. It was obtained from compact flows and integrable form limits, without cyclically tracing an unbounded commutator.

## Stress reduction

For \(a=0,1\) and any \(\eta>0\), the full matrix multiplication norm in (2) gives

\[
\left|\langle s^aF(\nabla V)\rangle\right|
\le\eta B_a+\frac{8Nd}{\eta}\langle s^a\rangle.
\tag{13}
\]

At \(\eta=1/2\), the exact quantum terms in (11) dominate these possible negative current terms. Thus the stresses are nonnegative in the thermal state, with the explicit two-sided estimates

\[
\begin{aligned}
\tfrac12B_0+4Nm^2\langle V\rangle+56Nd
&\le S_0
\le\tfrac32B_0+4Nm^2\langle V\rangle+88Nd,\\
\tfrac12B_1+4Nm^2\langle sV\rangle
+16N(8d+4)\langle s\rangle
&\le S_1\\
&\le\tfrac32B_1+4Nm^2\langle sV\rangle
+16N(10d+4)\langle s\rangle.
\end{aligned}
\tag{14}
\]

Since \(\langle V\rangle=O(N^2)\), \(\langle sV\rangle=O(N^3)\), and \(\langle s\rangle=O(N)\), this proves the exact reductions

\[
B_0=O_{m,I}(N^3)\ \Longleftrightarrow\
S_0=O_{m,I}(N^3),\qquad
B_1=O_{m,I}(N^4)\ \Longleftrightarrow\
S_1=O_{m,I}(N^4).
\tag{15}
\]

An upper bound on either stress suffices for its corresponding implication, since (14) already supplies positivity. The present weighted derivative bounds, however, give only

\[
0\le S_0\le6\mathcal P_1=O_{m,I}(N^4),\qquad
0\le S_1\le10\mathcal P_2=O_{m,I}(N^5).
\tag{16}
\]

They reproduce \(B_0=O(N^4)\) and \(B_1=O(N^5)\) and do not establish either improvement in (15). There is no replacement here of quantum kinetic stress by a classical integration-by-parts expression.

## Corner implication

For the Hermitian color response matrix from the variance derivation,

\[
K=\frac12\sum_I\{X_I,\nabla_I V\},\qquad
K_0=K-\frac{4V}{N}\mathbf1,\qquad
\operatorname{Tr}K_0^2
=\operatorname{Tr}K^2-\frac{16V^2}{N}
\le s\|\nabla V\|^2.
\tag{17}
\]

Thus the weighted stress improvement in (15) would imply \(\langle\operatorname{Tr}K_0^2\rangle=O(N^4)\). For fixed deletion \(k\ge1\), \(N\ge k+2\), and \(n=N-k\), let \(P\) be a Haar rank-\(n\) projector and let \(V_A(P)=(N/4)\sum_{I,J}\|[PX_IP,PX_JP]\|_{\rm HS}^2\). The already proved Haar reduction is

\[
\left|
\sqrt{\langle\operatorname{Var}_{\rm Haar}(V_A)\rangle}
-\sqrt{\frac{kn}{N(N^2-1)}
\langle\operatorname{Tr}K_0^2\rangle}
\right|
\le\frac{Ck^2}{N}\sqrt{\langle R^8\rangle}.
\tag{18}
\]

Together with \(\langle R^8\rangle=O(N^4)\), this would give the desired \(O_k(N^2)\) variance. Equivalence (15) concerns the force and its stress. It does not claim that the force criterion is necessary for the original matrix-response target.

Two elementary examples clarify this distinction. Embed \(t_1=\sigma_1/\sqrt2\), \(t_2=\sigma_2/\sqrt2\) in an \(SU(2)\) block. At \(X_1=t_1,X_2=t_2\), take \(Z_1=t_1,Z_2=-t_2\), with all other entries zero. Then

\[
V(X+tZ)=N(1-t^2)^2,\qquad D^2V_X[Z,Z]=-4N<0.
\tag{19}
\]

The Hessian is therefore indefinite despite the thermal positivity in (14). At the different configuration \(X_1=\sqrt N\,t_1,X_2=t_2\),

\[
\begin{gathered}
s=N+1,\qquad V=N^2,\qquad
\|\nabla V\|^2=4N^3(N+1),\\
s\|\nabla V\|^2=4N^3(N+1)^2,\qquad
\operatorname{Tr}K_0^2=8N^4-16N^3.
\end{gathered}
\tag{20}
\]

Haar averaging this configuration over its gauge orbit preserves every displayed scalar value and satisfies \(s^pV^q=O(N^{p+2q})\) for every fixed \(p,q\). Thus the scalar mixed-moment upper bounds and gauge invariance alone cannot imply the proposed stronger force orders. This orbit measure is not asserted to be a Gibbs state or a counterexample to a Gibbs improvement. It also has the desired matrix-response order despite its larger weighted force, exhibiting the loss in the final inequality of (17).

The result of this note is the fully justified physical Ward identity and its exact stress reduction. The actual improved stress, matrix response, and corner variance estimates remain unproved here.

## Independent check

The main assembly author and two separate reviewers each read this complete source and passed all twenty numbered equations and every proof. Each reviewer also obtained a full independent read from an existing secondary reviewer. These checks covered the Hessian and radial derivative constants, weighted-gradient integrability before integration by parts, the full physical flow and cutoff passage, the double-commutator sign, positive thermal stress bounds, corner normalization, and both embedded \(SU(2)\) examples. The final clarification of the Haar rank range and the sufficient-only force criterion was also read back and passed. No mathematical correction was required. The author separately completed a full read and checked equation numbering, local links, math delimiters, control characters, and whitespace.
