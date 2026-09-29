# Bosonic heat bound

This note proves a rank-uniform heat-trace estimate for the unregulated bosonic Hamiltonian in the normalization of [the problem](../input/problem.md). It then improves the logarithmic small-mass upper bounds for the full-singlet BFSS pressure and energy. The proof retains transverse quantum zero-point energy before applying Golden–Thompson. It does not assume a uniform bound for the pure quartic zero-dimensional matrix integral, whose prefactor remained unresolved in [the retained quartic comparison](thermal-infrared-bound.md#retained-quartic-comparison).

The complete [entry](../ENTRY.md) and problem were read. The full proof and its thermal consequence passed an [independent review](bosonic-heat-review.md), including a separate audit of the pair integral and its measure normalization. No full-sequence thermal limit or finite thermal mass-removal limit follows from the estimates below.

## Statement

Set

\[
d=N^2-1,\qquad r=N-1,\qquad p=\frac{N(N-1)}2,
\qquad d=2p+r.
\]

The letter \(p\) in these algebraic formulas counts positive roots; the BFSS pressure below is written \(p_{N,m}(\beta)\). On the scalar space \(L^2(\mathfrak h_N^9)\), where \(\mathfrak h_N\) is the real space of traceless Hermitian matrices with Euclidean metric \(\operatorname{Tr}(dX)^2\), define

\[
T_I=-\frac1{2N}\Delta_{X_I},\qquad T=\sum_{I=1}^9T_I,
\qquad
V=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad H_b=T+V.
\tag{1}
\]

These are the positive closed forms obtained from the smooth compactly supported core. Their conventions agree with \(\operatorname{Tr}(t^at^b)=\delta_{ab}\) and the bosonic part of the stated BFSS Hamiltonian.

**Theorem.** There is a numerical constant \(C<\infty\), independent of \(N\ge2\) and \(s>0\), such that

\[
\boxed{
\operatorname{Tr}_{L^2(\mathfrak h_N^9)}e^{-sH_b}
\le e^{CN^2}s^{-\kappa_N},
\qquad
\kappa_N=\frac{27}{4}(N^2+N-2).
}
\tag{2}
\]

In particular, this is the full scalar trace, without a gauge projection, and

\[
\limsup_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}e^{-sH_b}
\le C-\frac{27}{4}\log s.
\tag{3}
\]

The finite-rank exponent in (2) is \(27(N-1)/4\) larger than \(27d/4\). This correction vanishes after division by \(N^2\) at each fixed \(s\). No claim about the normalized pure quartic integral is needed or supplied.

## Form comparison

For a Hermitian matrix \(X\), let

\[
g(X)=\sum_{i<j}|\lambda_i(X)-\lambda_j(X)|,
\qquad \nu(X)=\operatorname{Tr}|X|.
\]

Fix \(I\), and consider the closed nonnegative form

\[
L_I=\sum_{J\ne I}T_J+
\frac N2\sum_{J\ne I}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{4}
\]

It has no derivatives in \(X_I\), so its lower bound can be computed fiberwise with \(X_I\) frozen. Diagonalize that fixed matrix, and write an off-diagonal entry of \(X_J\) as \((u_{ij}+iv_{ij})/\sqrt2\). Both \(u_{ij}\) and \(v_{ij}\) are orthonormal real coordinates. For the gap \(\Delta_{ij}=\lambda_i-\lambda_j\), their two-dimensional Hamiltonian is

\[
-\frac1{2N}(\partial_{u_{ij}}^2+\partial_{v_{ij}}^2)
+\frac N2\Delta_{ij}^2(u_{ij}^2+v_{ij}^2).
\]

It has ground energy \(|\Delta_{ij}|\): each real oscillator has frequency \(|\Delta_{ij}|\) and ground energy \(|\Delta_{ij}|/2\). The tracefree diagonal coordinates contribute a nonnegative free kinetic form. The same inequality remains valid at zero gaps. There are eight matrices \(X_J\), so

\[
L_I\ge8g(X_I).
\]

Conjugation is an orthogonal change of the transverse matrix coordinates. Since no \(X_I\) derivative occurs in \(L_I\), diagonalizing the frozen fiber creates no gauge-orbit kinetic term. Integration over \(X_I\) therefore proves this as a quadratic-form inequality on the original matrix space. Summing (4) gives

\[
\sum_I L_I=8T+2V\ge8\sum_Ig(X_I),
\qquad
H_b\ge\sum_Ig(X_I).
\tag{5}
\]

For a tracefree eigenvalue vector, the triangle inequality gives

\[
2g(X)=\sum_{i,j}|\lambda_i-\lambda_j|
\ge\sum_i\left|N\lambda_i-\sum_j\lambda_j\right|
=N\nu(X).
\]

Consequently,

\[
\boxed{
H_b\ge\frac N2\sum_I\nu(X_I),
\qquad
H_b\ge\frac12T+\frac12V+\frac N4\sum_I\nu(X_I).
}
\tag{6}
\]

The second inequality follows by applying the first to one half of \(H_b\). All inequalities extend from the smooth core to the respective closed forms. Define the comparison operator

\[
B=\frac12T+W,
\qquad
W=\frac12V+\frac N4\sum_I\nu(X_I).
\tag{7}
\]

Since \(\sum_I\nu(X_I)\ge(\sum_I\|X_I\|_{\rm HS}^2)^{1/2}\), the potential \(W\) tends to infinity at spatial infinity. The compact embedding of its form domain implies compact resolvent for \(B\); (6) also implies compact resolvent for \(H_b\). Min–max comparison gives \(\lambda_j(H_b)\ge\lambda_j(B)\). Thus heat-trace comparison below uses eigenvalue ordering, not operator monotonicity of the exponential.

## Pair integral

For \(a,q>0\), define

\[
I_N(a,q)=\int_{\mathfrak h_N^2}
e^{-aN[\nu(A)+\nu(B)]-qN\|[A,B]\|_{\rm HS}^2}\,dA\,dB.
\]

**Lemma.** For each fixed \(a>0\), a constant \(C_a\) independent of \(N\ge2\) and \(q>0\) satisfies

\[
I_N(a,q)\le e^{C_aN^2}N^{-d}q^{-p}.
\tag{8}
\]

Let \(\mathcal H_N=\{\lambda\in\mathbb R^N:\sum_i\lambda_i=0\}\), with its induced Euclidean measure. The Weyl formula for the Hilbert–Schmidt measure is

\[
\int_{\mathfrak h_N}f(A)\,dA
=c_N\int_{\mathcal H_N}f(\operatorname{diag}\lambda)
\Delta(\lambda)^2\,d\lambda,
\qquad
c_N=\frac{(2\pi)^p}{\prod_{j=1}^N j!},
\tag{9}
\]

for conjugation-invariant integrands. Here \(\Delta(\lambda)=\prod_{i<j}(\lambda_i-\lambda_j)\); eigenvalues are not restricted to an ordered chamber. One way to fix the normalization is the Gaussian identity on all Hermitian matrices: the matrix integral is \((2\pi)^{N^2/2}\), while its eigenvalue integral is \((2\pi)^{N/2}\prod_{j=1}^Nj!\). The eigenvalue identity follows by writing the Vandermonde in monic Hermite polynomials and using their squared norms \(\sqrt{2\pi}\,k!\). Separating the orthonormal scalar coordinate \(\operatorname{Tr}A/\sqrt N\) from both integrals gives exactly (9), with no additional factor of \(N\).

After integrating or transforming \(B\) simultaneously, the integrand in \(A\) is conjugation invariant. Pinching \(B\) to its diagonal in this eigenbasis gives

\[
\nu(B)\ge\sum_i|B_{ii}|.
\]

This follows, for example, by expressing diagonal pinching as an average of diagonal unitary conjugations and using convexity and unitary invariance of the trace norm. If \(B_{ij}=(u_{ij}+iv_{ij})/\sqrt2\), then

\[
\|[\operatorname{diag}\lambda,B]\|_{\rm HS}^2
=\sum_{i<j}(\lambda_i-\lambda_j)^2(u_{ij}^2+v_{ij}^2).
\]

For pairwise distinct eigenvalues, integrating these real coordinates produces

\[
\prod_{i<j}\frac{\pi}{qN(\lambda_i-\lambda_j)^2}
=\left(\frac\pi{qN}\right)^p\Delta(\lambda)^{-2}.
\]

The inverse Vandermonde cancels (9) exactly. The repeated-eigenvalue set has measure zero; Tonelli's theorem applies to the nonnegative integrands, and the resulting canceled expression is integrable. Hence

\[
I_N(a,q)\le
c_N\left(\frac\pi{qN}\right)^p L_N(a)^2,
\qquad
L_N(a)=\int_{\mathcal H_N}e^{-aN\sum_i|\lambda_i|}\,d\lambda.
\tag{10}
\]

The constants have the required rank dependence. First,

\[
\begin{aligned}
\log\prod_{j=1}^Nj!
&=\sum_{k=1}^N(N-k+1)\log k\\
&\ge\frac{N(N+1)}2\log N
-N\sum_{k=1}^N\log(N/k)\\
&\ge p\log N-N^2,
\end{aligned}
\]

using \(N!\ge(N/e)^N\). Therefore \(c_N\le(2\pi)^pe^{N^2}N^{-p}\). Second, \(\sum_i|\lambda_i|\ge|\lambda|_2\) and \(\dim\mathcal H_N=r\), so

\[
L_N(a)\le
\frac{|S^{r-1}|\Gamma(r)}{(aN)^r}
=\frac{2\pi^{r/2}\Gamma(r)}{\Gamma(r/2)(aN)^r}
\le C_a^rN^{-r/2}.
\tag{11}
\]

The last bound uses \(\Gamma(r)/\Gamma(r/2)\le C^rr^{r/2}\) and \(r\le N\); it also holds at \(r=1\) by enlarging \(C\). The factors in (10) therefore give \(N^{-p}N^{-p}N^{-r}=N^{-d}\); every remaining factor is at most \(e^{C_aN^2}\). This proves (8) for all \(q>0\).

## Cycle estimate

Put \(Y_{10}=Y_1\), and let

\[
J_N(a,q)=\int_{\mathfrak h_N^9}
\exp\left[-aN\sum_{I=1}^9\nu(Y_I)
-qN\sum_{I=1}^9\|[Y_I,Y_{I+1}]\|_{\rm HS}^2\right]dY.
\]

The symmetric, nonnegative kernel

\[
k(A,B)=\exp\left[-\frac{aN}{2}(\nu(A)+\nu(B))
-qN\|[A,B]\|_{\rm HS}^2\right]
\]

satisfies \(\int k^2=I_N(a,2q)<\infty\). Each variable occurs in two adjacent factors, so the integrand defining \(J_N\) is exactly \(\prod_{I=1}^9k(Y_I,Y_{I+1})\).

For completeness, the cycle inequality can be justified without asserting positivity of the integral operator. Restrict every matrix to a compact ball and approximate the integrals by the same finite partition and sample points. The weighted kernel matrix has entries \(K_{ij}=k(y_i,y_j)\sqrt{w_iw_j}\), where \(w_i\) is the volume of a cell. It is a finite real symmetric matrix. Its cycle sum is \(\operatorname{Tr}K^9\), and

\[
\operatorname{Tr}K^9
\le\sum_j|\lambda_j(K)|^9
\le\left(\sum_j\lambda_j(K)^2\right)^{9/2}
=\left(\sum_{i,j}K_{ij}^2\right)^{9/2}.
\]

Continuity of \(k\) gives convergence of the finite sums on each compact ball. Monotone convergence then lets the radius increase to infinity. It follows that

\[
\boxed{
J_N(a,q)\le I_N(a,2q)^{9/2}
\le e^{C_aN^2}N^{-9d/2}q^{-9p/2}.
}
\tag{12}
\]

Equivalently, this is the Hilbert–Schmidt bound on the trace of the ninth power of the symmetric kernel. The proof does not require its eigenvalues to be nonnegative.

## Heat trace

Golden–Thompson for the scalar Schrödinger operator (7), or its Dirichlet-box approximation followed by domain exhaustion, gives

\[
\begin{aligned}
\operatorname{Tr}e^{-sH_b}
&\le\operatorname{Tr}e^{-sB}\\
&\le\left(\frac N{\pi s}\right)^{9d/2}
\int\exp\left[-\frac s2V(X)-\frac{sN}4\sum_I\nu(X_I)\right]dX.
\end{aligned}
\tag{13}
\]

The diagonal free heat kernel is \((N/(\pi s))^{9d/2}\), because \(T/2=-\Delta/(4N)\). The integral on the right is finite even after dropping its quartic term, since the trace norm dominates the Euclidean norm. Thus the usual trace inequality and its exhaustion limit are applicable without assuming the desired bosonic trace finiteness in advance.

Retain only the nine distinct unordered pairs of the cycle in the positive potential. Since \(V/2=(N/4)\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2\), set \(X_I=s^{-1}Y_I\) to obtain

\[
\int e^{-sV/2-(sN/4)\sum_I\nu(X_I)}\,dX
\le s^{-9d}J_N\left(\frac14,\frac{s^{-3}}4\right)
\le e^{CN^2}N^{-9d/2}s^{-9d+27p/2}.
\tag{14}
\]

The fixed factors \(4^{9p/2}\), \(\pi^{-9d/2}\), and those in (8) are absorbed into \(e^{CN^2}\). Combining (13) and (14) cancels all powers of \(N\) and gives

\[
\operatorname{Tr}e^{-sH_b}
\le e^{CN^2}s^{-27d/2+27p/2},
\qquad
\frac{27}{2}(d-p)=\frac{27}{4}(N^2+N-2).
\]

This proves (2). Every estimate used holds for every positive \(s\), including the pair estimate at arbitrarily small \(q=s^{-3}/4\). The constant therefore has no hidden dependence on \(s\). At large \(s\), a polynomial upper bound tending to zero is legitimate: the bosonic operator is confining and has a positive ground energy, and its actual heat trace decays faster. No restriction such as \(s\le1\) is imposed in the proof.

## BFSS pressure

Write \(H_{N,m}=H_N+M\), where \(M=Nm^2R^2/2\) and \(R^2=\sum_I\operatorname{Tr}X_I^2\). Use the already established singlet form positivity \(H_N\ge0\) and pointwise estimate \(\|F(X)\|\le\sqrt{32Nd}\,R\) from [the operator and pressure calculation](pressure-limit.md#fermion-estimate). For \(0<\delta\le1\), the scalar square completion gives, on the singlet space,

\[
\begin{aligned}
H_{N,m}
&=(1-\delta)H_N+\delta H_b+\delta F+M\\
&\ge\delta H_b+\frac12M-\frac{32\delta^2d}{m^2}
\ge\delta H_b-\frac{32\delta^2d}{m^2}.
\end{aligned}
\tag{15}
\]

The scalar operator \(H_b\) is gauge invariant. Apply min–max on the singlet subspace of its tensor product with the fermion space, then enlarge its heat trace to the entire tensor product. The fermion dimension is exactly \(2^{8d}\). Equation (2) yields the unconditional bound

\[
\boxed{
p_{N,m}(\beta)\le C+\frac{8d}{N^2}\log2
+\frac{32\beta\delta^2d}{N^2m^2}
-\frac{\kappa_N}{N^2}\log(\beta\delta).
}
\tag{16}
\]

The minimizing choice before the constraint \(\delta\le1\) is

\[
\delta_*=m\sqrt{\frac{\kappa_N}{64\beta d}}.
\]

Since

\[
\frac{\kappa_N}{d}=\frac{27}{4}\frac{N+2}{N+1}\le9,
\]

this choice is admissible at every rank whenever \(0<m\le(8/3)\sqrt\beta\). Substitution gives

\[
\begin{aligned}
p_{N,m}(\beta)\le{}&C+8\eta_N\log2
+\frac{\alpha_N}{2}\left[1+\log\frac{64\eta_N}{\alpha_N}\right]\\
&-\frac{\alpha_N}{2}\log\beta
+\alpha_N\log\frac1m,
\qquad
\eta_N=\frac d{N^2},\quad
\alpha_N=\frac{\kappa_N}{N^2}.
\end{aligned}
\tag{17}
\]

The first line is bounded above by a numerical constant \(C_0\), uniformly in rank. In particular,

\[
\boxed{
p_{N,m}(\beta)\le C_0-\frac{\alpha_N}{2}\log\beta
+\alpha_N\log\frac1m,
\qquad 0<m\le\frac83\sqrt\beta.
}
\tag{18}
\]

The two rank coefficients must be distinguished:

\[
\boxed{
\sup_{N\ge2}\alpha_N=\frac{243}{32}
\quad\text{(attained at }N=4\text{)},
\qquad
\lim_{N\to\infty}\alpha_N=\frac{27}{4}.
}
\tag{19}
\]

Indeed, \(\alpha_N=(27/4)(1+1/N-2/N^2)\); the real function in parentheses increases up to \(N=4\) and decreases afterwards. Thus, at each fixed \(\beta>0\),

\[
\sup_{N\ge2}p_{N,m}(\beta)
\le\frac{243}{32}\log(1/m)+O_\beta(1),
\tag{20}
\]

whereas rank-first control is

\[
\boxed{
\limsup_{N\to\infty}p_{N,m}(\beta)
\le C_0-\frac{27}{8}\log\beta
+\frac{27}{4}\log\frac1m.
}
\tag{21}
\]

No pressure limit is assumed in either statement.

## Thermal mass coefficient

Use the existing singlet Gaussian lower bound

\[
p_{N,m}(\beta)\ge-\beta\eta_Nc_m,
\qquad c_m=\frac{27}{4}+\frac{9m^2}{8}.
\]

Convexity in inverse temperature, rather than differentiation of an upper bound, gives for each fixed \(0<\theta<1\)

\[
E_{N,m}(1/\beta)
\le\frac{p_{N,m}(\theta\beta)-p_{N,m}(\beta)}{(1-\theta)\beta}.
\]

Consequently, whenever \(m\le(8/3)\sqrt{\theta\beta}\),

\[
\boxed{
0\le E_{N,m}(1/\beta)
\le\frac{\eta_Nc_m}{1-\theta}
+\frac{C_0-(\alpha_N/2)\log(\theta\beta)
+\alpha_N\log(1/m)}{(1-\theta)\beta}.
}
\tag{22}
\]

Taking \(\theta=1/2\) supplies the direct replacement for the half-temperature estimate in [thermal scaling](thermal-scaling.md#logarithmic-bound):

\[
\begin{aligned}
\sup_{N\ge2}E_{N,m}(t)
&\le\frac{243}{16}\,t\log(1/m)+O_t(1),\\
\limsup_{N\to\infty}E_{N,m}(t)
&\le\frac{27}{2}\,t\log(1/m)+O_t(1).
\end{aligned}
\tag{23}
\]

The first statement is uniform in every rank. The second takes the rank limsup at each fixed positive mass. Both are unconditional bounds for sufficiently small mass at each fixed \(t>0\).

There is a stronger explicit bound with a slowly moving secant. Put \(\ell=\log(1/m)\ge2\) and choose \(\theta=1/\ell\). For each fixed \(\beta>0\), the admissibility condition \(m\le(8/3)\sqrt{\beta/\ell}\) holds for every sufficiently small mass, uniformly in rank. Equation (22) becomes

\[
E_{N,m}(t)
\le\frac{\eta_Nc_m}{1-1/\ell}
+\frac{t}{1-1/\ell}
\left[C_0+\alpha_N\ell+\frac{\alpha_N}{2}\log(\ell t)\right].
\]

Here \(c_m\) is bounded for \(m\le1\), \(\eta_N\le1\), and \(\alpha_N\le243/32\). Moreover, multiplying \(\ell+(1/2)\log\ell\) by \((1-1/\ell)^{-1}\) changes it by a bounded quantity on \(\ell\ge2\). Therefore a constant \(C_t<\infty\), independent of rank and small mass, gives

\[
\boxed{
E_{N,m}(t)
\le\alpha_Nt\left[\log\frac1m
+\frac12\log\log\frac1m\right]+C_t.
}
\tag{24}
\]

In particular, the coefficient is \(243/32\) after taking the supremum over every rank and \(27/4\) after first taking the rank limsup at fixed mass. The \(\log\log(1/m)\) term is explicit and cannot be silently included in \(O_t(1)\).

Dividing (24) by \(\log(1/m)\) proves the asymptotic coefficients

\[
\boxed{
\limsup_{m\downarrow0}
\frac{\sup_{N\ge2}E_{N,m}(t)}{\log(1/m)}
\le\frac{243}{32}\,t,
\qquad
\limsup_{m\downarrow0}
\frac{\limsup_{N\to\infty}E_{N,m}(t)}{\log(1/m)}
\le\frac{27}{4}\,t.
}
\tag{25}
\]

Alternatively, (25) follows directly by fixing \(\theta>0\) in (22), letting \(m\downarrow0\) after division by \(\log(1/m)\), and only then letting \(\theta\downarrow0\). Each coefficient in (25) can be enlarged by any fixed positive amount to obtain an upper bound with an additive \(O_t(1)\) term depending also on that enlargement. Neither (24) nor (25) asserts an \(O_t(1)\) remainder at the exact coefficient of \(\log(1/m)\).

The logarithm still diverges at zero mass. Thus (18)–(25) improve the unconditional upper envelope but establish neither finite rank-first thermal mass removal nor the \(14/5\) energy law. The unresolved pure quartic integral prefactor is bypassed for this improvement; uniqueness of the planar limit and cancellation of the remaining thermal infrared growth remain separate problems.
