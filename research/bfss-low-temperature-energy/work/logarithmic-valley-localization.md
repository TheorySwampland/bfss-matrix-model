# Logarithmic valley localization

This note constructs a global, mass-independent valley partition whose complete IMS multiplier has a small relative bound with respect to the original physical Hamiltonian. The valley threshold grows logarithmically with radius. The resulting two-domain heat comparison keeps the same regulator mass and changes inverse temperature by \(O(N^{-3})\), with an additive energy allowance \(O(N^{-2})\). It does not bound the heat trace inside the enlarged valley.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The inputs are the original [quartic gradient estimate](cluster-global-control.md#localization-error), the full-Fock [fermion estimate](pressure-limit.md#fermion-estimate), the [nonnegative physical form](operator-audit.md#positivity), and the [bosonic heat bound](bosonic-heat-bound.md#statement). Every local operator below retains the original kinetic, quartic, Yukawa and mass terms.

The [independent review](logarithmic-valley-localization-review.md) checks all 28 equations and the physical form and trace passages. The [fixed-threshold obstruction](valley-ims-form-obstruction.md) proves failure of a mass-uniform relative bound for the original constant-threshold IMS multiplier; the bound here concerns the radius-dependent partition in (3).

## Definition

For \(N\ge2\), set

\[
d=N^2-1,\qquad a=\sqrt{32Nd},\qquad
R^2=\sum_I\operatorname{Tr}X_I^2,\qquad
\rho=\sqrt{R^2+N},\qquad
u=\frac{V}{a\rho},\qquad
y=\log\frac{\rho}{\sqrt N}.
\tag{1}
\]

Both \(u\) and \(y\) are smooth gauge-invariant functions on the entire configuration space, including the origin, and \(y\ge0\). Write \(q_m\) for the original nonnegative singlet form of \(H_{N,m}=T+V+F+M_m\), allowing \(m=0\).

Fix a smooth nondecreasing function \(\theta:\mathbb R\to[0,\pi/2]\) which is zero on \((-\infty,0]\) and equals \(\pi/2\) on \([1,\infty)\). Put

\[
K=\|\theta'\|_\infty,\qquad
\Delta=2K,\qquad
\eta=\frac{K^2}{4Nd\Delta^2}=\frac1{16Nd},\qquad
\lambda=2\eta=\frac1{8Nd},\qquad
\ell=\log\frac1\lambda=\log(8Nd).
\tag{2}
\]

Here \(K\ge\pi/2\), and \(\lambda\le1/48\). The cutoff profile and \(\Delta\) are fixed independently of rank, mass and temperature. Define

\[
t_N(X)=2+\Delta\left(4+\frac{y(X)}{\ell}\right),
\qquad
\chi_{\mathrm v}=\cos\theta\left(\frac{u-t_N}{\Delta}\right),
\qquad
\chi_{\mathrm b}=\sin\theta\left(\frac{u-t_N}{\Delta}\right).
\tag{3}
\]

These smooth invariant scalar functions satisfy \(\chi_{\mathrm v}^2+\chi_{\mathrm b}^2=1\). Use the open invariant domains

\[
\mathcal V_N^{\log}=\{u<t_N+2\Delta\},
\qquad
\mathcal B_N^{\log}=\{u>t_N-\Delta\}.
\tag{4}
\]

They cover the complete configuration space. The closed cutoff supports lie respectively in \(\{u\le t_N+\Delta\}\) and \(\{u\ge t_N\}\), leaving strict margins inside (4). The domains and cutoffs do not depend on \(m\) or \(\beta\).

The exact kinetic IMS multiplier is

\[
W_N=\frac{|\nabla\chi_{\mathrm v}|^2+
|\nabla\chi_{\mathrm b}|^2}{2N}
=\frac{\theta'((u-t_N)/\Delta)^2}{2N\Delta^2}
|\nabla(u-t_N)|^2.
\tag{5}
\]

## Form bound

Define

\[
\begin{aligned}
A_N&=\frac{K^2}{8N^2(\log2)^2},
&
D_N&=\frac{K^2}{4N^2\ell^2},
\\
\varepsilon_N&=\frac{4\eta}{1-\lambda}
=\frac{2}{8Nd-1},
&
C_N&=\varepsilon_N A_N+
8\eta a\sqrt N\,\lambda^3+D_N.
\end{aligned}
\tag{6}
\]

Then, for every \(m\ge0\), the closed physical form satisfies

\[
\boxed{
\|W_N^{1/2}\Psi\|^2
\le\varepsilon_N q_m[\Psi]+C_N\|\Psi\|^2,
\qquad \Psi\in D(q_m).
}
\tag{7}
\]

The constants are independent of \(m\), and

\[
\varepsilon_N=O(N^{-3}),\qquad
C_N=O(N^{-2}).
\tag{8}
\]

The proof uses radial shells only to establish (7). The final partition and heat comparison have exactly two labels.

## Gradient

The quartic potential is homogeneous of degree four, so \(X\cdot\nabla V=4V\). Combining this identity with the established bound \(|\nabla V|^2\le16NR^2V\) gives

\[
\begin{aligned}
|\nabla u|^2
&=\frac{|\nabla V|^2}{a^2\rho^2}
-\frac{8V^2}{a^2\rho^4}
+\frac{V^2R^2}{a^2\rho^6}
\\
&\le\frac{16NR^2V}{a^2\rho^2}
\le\frac{16NV}{a^2},
\qquad
\frac{|\nabla u|^2}{2N}\le\frac{V}{4Nd}.
\end{aligned}
\tag{9}
\]

The omitted pair of terms is nonpositive because \(R^2\le\rho^2\). This proves the estimate also at \(V=0\), without dividing by \(V\). The radial logarithm obeys

\[
\nabla y=\frac{X}{\rho^2},
\qquad
|\nabla y|^2=\frac{R^2}{(R^2+N)^2}\le\frac1{4N}.
\tag{10}
\]

Let \(\mathcal T_N=\{t_N\le u\le t_N+\Delta\}\). Equations (5), (9), (10) and \(|v-w|^2\le2|v|^2+2|w|^2\) imply the pointwise estimate

\[
W_N\le2\eta V\,\mathbf1_{\mathcal T_N}+D_N.
\tag{11}
\]

The following iteration controls the first term as a quadratic form, using the complete nonnegative Hamiltonian.

## Nested cutoff

For an integer \(j\ge1\), define

\[
g_j=\sin\theta\left(\frac{u-2-(j-1)\Delta}{\Delta}\right),
\qquad
h_j=\cos\theta\left(\frac{u-2-(j-1)\Delta}{\Delta}\right).
\tag{12}
\]

Thus \(g_j^2+h_j^2=1\), \(g_j\) is supported in \(u\ge2+(j-1)\Delta\), and \(g_j=1\) where \(u\ge2+j\Delta\). Its transition lies where \(g_{j-1}=1\) when \(j\ge2\).

Fix a compactly supported invariant smooth vector \(\psi\), with \(R\le R_{\max}\) on its support. Set

\[
E_0(\psi)=\int V|\psi|^2,\qquad
E_j(\psi)=\int Vg_j^2|\psi|^2\quad(j\ge1).
\tag{13}
\]

The full-Fock bound \(F\ge-aR\), together with \(T,M_m\ge0\), gives

\[
E_0(\psi)\le q_m[\psi]+aR_{\max}\|\psi\|^2.
\tag{14}
\]

On the support of \(g_j\), \(V\ge2a\rho\ge2aR\), hence \(V+F\ge V/2\). The two-cutoff IMS identity, positivity of \(q_m[h_j\psi]\), (9), and the preceding nesting give

\[
\begin{aligned}
E_j(\psi)
&\le2q_m[g_j\psi]
\\
&\le2q_m[\psi]
+2\frac{K^2}{\Delta^2}
\int_{\{2+(j-1)\Delta\le u\le2+j\Delta\}}
\frac{|\nabla u|^2}{2N}|\psi|^2
\\
&\le2q_m[\psi]+\lambda E_{j-1}(\psi).
\end{aligned}
\tag{15}
\]

For \(j=1\), the last line uses \(E_0\), with no fictitious zeroth cutoff. Iterating (15) and then using (14) yields

\[
\begin{aligned}
E_j(\psi)
&\le
\left(\frac{2(1-\lambda^j)}{1-\lambda}+\lambda^j\right)
q_m[\psi]
+\lambda^j aR_{\max}\|\psi\|^2
\\
&\le\frac2{1-\lambda}q_m[\psi]
+\lambda^j aR_{\max}\|\psi\|^2.
\end{aligned}
\tag{16}
\]

Nonnegativity of \(q_m\) justifies the last simplification. In particular, the iteration never bounds the original quartic expectation by the total energy alone.

## Radial shell

Put \(h=\log2\). For \(sh\le y\le(s+1)h\), \(s=0,1,\ldots\), define the only nonzero radial factors on that interval by

\[
\varphi_s=\cos\theta(y/h-s),\qquad
\varphi_{s+1}=\sin\theta(y/h-s).
\tag{17}
\]

The constant extensions and flat endpoints of \(\theta\) make these functions globally smooth. In particular, \(y(X)\) is smooth at \(X=0\), so the first shell introduces no radial singularity. This locally finite invariant partition satisfies

\[
\begin{aligned}
&\sum_{s\ge0}\varphi_s^2=1,
\qquad
\frac1{2N}\sum_{s\ge0}|\nabla\varphi_s|^2
\le A_N,
\\
&R\le\sqrt N\,2^{s+1}\quad
\text{on }\operatorname{supp}\varphi_s,
\\
&(s-1)h\le y\le(s+1)h\quad
\text{on }\operatorname{supp}\varphi_s,\quad s\ge1.
\end{aligned}
\tag{18}
\]

The first line follows directly from (10). For a compact core vector, only finitely many shells contribute, and the exact radial IMS identity gives

\[
\sum_{s\ge0}q_m[\varphi_s\Psi]
\le q_m[\Psi]+A_N\|\Psi\|^2.
\tag{19}
\]

Choose the shell-dependent integer

\[
j_0=4,\qquad
j_s=\left\lfloor4+\frac{(s-1)h}{\ell}\right\rfloor
\quad(s\ge1).
\tag{20}
\]

Every \(j_s\ge4\). On \(\mathcal T_N\cap\operatorname{supp}\varphi_s\), the defining inequality for \(t_N\) implies \(u\ge2+j_s\Delta\). Thus \(g_{j_s}=1\) there. Also,

\[
\lambda^{j_s}\sqrt N\,2^{s+1}
\le4\sqrt N\,\lambda^3\quad(s\ge0).
\tag{21}
\]

For \(s\ge1\), use \(j_s\ge3+(s-1)h/\ell\), so that \(\lambda^{j_s}\le\lambda^3 2^{-(s-1)}\). For \(s=0\), the left side is \(2\sqrt N\lambda^4\), which obeys the same bound.

Applying (16) to \(\varphi_s\Psi\), summing, and using (19)–(21) proves

\[
\begin{aligned}
\int_{\mathcal T_N}V|\Psi|^2
&\le\sum_sE_{j_s}(\varphi_s\Psi)
\\
&\le\frac2{1-\lambda}
\bigl(q_m[\Psi]+A_N\|\Psi\|^2\bigr)
+4a\sqrt N\,\lambda^3\|\Psi\|^2.
\end{aligned}
\tag{22}
\]

Combining (11) with (22) proves (7) on the invariant compact core, with exactly the constants in (6). The terminal contribution to \(C_N\) is \(O(N^{-10})\); the radial derivative of the final threshold supplies the larger \(O(N^{-2}\ell^{-2})\) term. The weaker uniform statement (8) is sufficient here.

## Closed form

The invariant compact smooth vectors are a form core for \(q_m\). Indeed, invariant radial sine/cosine cutoffs have a uniformly bounded kinetic IMS cost, so positivity and core density first give convergence in the \(q_0\)-form norm. Dominated convergence gives convergence in the mass norm as well. On each bounded support, multiplication by the mass potential is bounded, and approximation in the original compact core, followed by a slightly larger radial cutoff, finishes the argument.

The bound on the core makes \(\Psi\mapsto W_N^{1/2}\Psi\) continuous in the norm \((q_m[\Psi]+\|\Psi\|^2)^{1/2}\). Multiplication by the nonnegative measurable function \(W_N^{1/2}\) is closed in \(L^2\). Approximation by the invariant compact core therefore extends (7) to every \(\Psi\in D(q_m)\).

Let \(q_m^{\mathrm v,D}\) and \(q_m^{\mathrm b,D}\) be the original singlet Dirichlet forms on (4). For a compact core vector, the strict cutoff margins imply that \(\chi_{\mathrm v}\Psi\) and \(\chi_{\mathrm b}\Psi\) belong to the corresponding local cores. Only a margin on each compact support is needed. Every local form is nonnegative because extension by zero places its core in the original nonnegative singlet form.

The exact IMS identity and (7) now give

\[
\begin{aligned}
q_m^{\mathrm v,D}[\chi_{\mathrm v}\Psi]
+q_m^{\mathrm b,D}[\chi_{\mathrm b}\Psi]
&=q_m[\Psi]+\|W_N^{1/2}\Psi\|^2
\\
&\le(1+\varepsilon_N)q_m[\Psi]
+C_N\|\Psi\|^2.
\end{aligned}
\tag{23}
\]

Nonnegativity of both local forms extends this identity and inequality by continuity to the full closed domain. The resulting map
\(\Psi\mapsto(\chi_{\mathrm v}\Psi,\chi_{\mathrm b}\Psi)\) is an isometry into the direct sum of the two local form domains. It preserves the complete physical singlet condition. At \(m=0\), this argument concerns the complete closed form; it does not assert separate finiteness of the kinetic, quartic and Yukawa terms for arbitrary vectors in that domain.

## Heat comparison

Write \(Z_{N,m}^{\mathrm v,\log,D}\) and \(Z_{N,m}^{\mathrm b,\log,D}\) for the ordinary full-singlet local heat traces. For \(m>0\), all three operators have compact resolvent and finite positive-time heat traces by the original oscillator comparison and Dirichlet min–max. Set

\[
\beta_N=\frac{\beta}{1+\varepsilon_N}.
\tag{24}
\]

Min–max applied to the isometry in (23) gives
\(\mu_k\le(1+\varepsilon_N)E_k+C_N\), where \(\mu_k\) are the direct-sum eigenvalues and \(E_k\) are the full-space eigenvalues. Consequently,

\[
\boxed{
Z_{N,m}(\beta)
\le
\exp\left(\frac{\beta C_N}{1+\varepsilon_N}\right)
\left[
Z_{N,m}^{\mathrm v,\log,D}(\beta_N)
+Z_{N,m}^{\mathrm b,\log,D}(\beta_N)
\right].
}
\tag{25}
\]

The regulator mass is exactly the same in all three traces. No coefficient in either local Hamiltonian is altered, and no additive vacuum subtraction is made. The change is entirely in the displayed inverse temperature and scalar prefactor. Eigenvalue ordering proves (25); operator monotonicity of the exponential is not used.

The same inequality holds at \(m=0\) with traces in \([0,\infty]\). If its right side is infinite, the assertion is automatic. If that side is finite, the direct-sum form embedding is compact. Equation (23) and the isometry then imply compactness of the full form embedding, so the same min–max argument applies. This observation does not claim that either massless valley trace or the complete massless trace is finite.

On the bulk domain, \(u>t_N-\Delta\ge2+3\Delta>2\), so \(V+F\ge V/2\). Dropping the nonnegative mass, retaining the entire fermion dimension, and using the bosonic heat theorem after quartic dilation gives

\[
\begin{aligned}
Z_{N,m}^{\mathrm b,\log,D}(s)
&\le B_N(s)
:=
2^{8d}e^{C_bN^2}(s2^{-1/3})^{-\kappa_N},
\\
\kappa_N&=\frac{27}{4}(N^2+N-2),
\qquad s>0,\quad m\ge0.
\end{aligned}
\tag{26}
\]

The same argument proves compactness and heat finiteness of this bulk restriction at zero mass. Thus (25)–(26) give a global two-domain reduction with mass-independent errors:

\[
\boxed{
Z_{N,m}(\beta)
\le e^{\beta C_N/(1+\varepsilon_N)}
\left[
Z_{N,m}^{\mathrm v,\log,D}(\beta_N)+B_N(\beta_N)
\right].
}
\tag{27}
\]

At fixed \(\beta\), the scalar prefactor is \(1+O_\beta(N^{-2})\), and \(\beta-\beta_N=O_\beta(N^{-3})\), uniformly in the regulator mass. These facts alone do not permit replacing the valley trace at \(\beta_N\) by its value at \(\beta\) with a mass-independent error; that would require additional temperature control.

## Remaining valley

The enlarged valley still has a quantitative commuting character at large normalized radius. Put \(L=R/\sqrt N>0\), \(Y_I=X_I/L\), and \(\|A\|_{2,N}^2=N^{-1}\operatorname{Tr}(A^\dagger A)\). Then \(\sum_I\|Y_I\|_{2,N}^2=1\), and (4) implies

\[
\begin{aligned}
\sum_{I<J}\|[Y_I,Y_J]\|_{2,N}^2
&=\frac{2V(X)}{N^2L^4}
\\
&<
8\sqrt2\,\frac{\sqrt d}{N}
\left(
2+6\Delta+\frac{\Delta}{2\ell}\log(1+L^2)
\right)
\frac{\sqrt{1+L^2}}{L^4}.
\end{aligned}
\tag{28}
\]

For \(L\ge1\), the right side is \(O((1+\log L)L^{-3})\) uniformly in \(N\). The construction enlarges the constant-threshold valley by a logarithmic factor while preserving its small normalized commutators at large radius.

Equation (27) does not count the low-energy states in this remaining region. It proves neither a global mass-uniform heat upper bound nor a full-sequence rank limit, a thermal mass-removal limit, or the prescribed low-temperature coefficient. It supplies a global physical localization that controls its own IMS error without spending any of the regulator mass.
