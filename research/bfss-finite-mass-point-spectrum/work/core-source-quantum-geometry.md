# Actual source quantum geometry

This batch replaces an insufficient orbit-cover strategy by an actual quantum macrochart interface. A normalized scalar reference frame, followed by finite propagation for the heat operator, transfers the original source to genuine macro Dirichlet heat operators with an operator-norm error before the source count. For a component gap of order $x/\sqrt N$ and heat time of order $d/x$, the error is $O((Nx^3)^{-1})+O(e^{-cNx^3})$. The source covariance between different labels is retained, and the fallback component is not discarded.

Inside a genuine two-cluster chart, the full gauge-slice density has an exact harmonic square root. Its scalar half-density potential therefore vanishes. The actual additional principal derivative square remains essential: together with the transverse quartic matrix it supplies the full normal oscillator frequencies and their fermionic cancellation. The resulting block comparison retains both complete ordinary child Hamiltonians, their inherited scaling, the relative-center kinetic term, every child Clifford state, and the residual Gauss constraint. For a shrinking residual radius $r_0=cX^{-1/2}$, the actual native macrochart heat at $t=A/X$ has a strictly negative logarithmic rate per $d$, for fixed sufficiently large $A$. This estimate includes the complete kinematic child Fock space and is uniform in both block sizes $m,n\ge2$. The precise native comparison and its range are stated below.

The geometric obstruction is also made quantitative. A large commuting block center leaves an extensive ordinary internal matrix algebra. Its actual gauge quotient requires more orbit tubes than the preceding single-tube heat budget can absorb, even when $U\lesssim x^{-2}$. A genuine peeled color places this family inside the support of the actual outgoing source. Thus a purely geometric few-tube argument cannot be substituted for the surviving child quantum dynamics.

The entry was read in full at the start of this batch. Only the present research unit and temporary files were used. Accepted interfaces are the actual normalization and original localized heat in [the interacting band quantum calculation](core-interacting-band-quantum.md), the exact all-rank slice identity in [the gap capture calculation](core-gap-capture.md), and the global canonical slow-charge realization in [the pair-metric calculation](core-quadratic-pair-metric.md). Their unchanged proofs were not re-audited. The current source support, normalized heat reference frame, and complete cross-label covariance are recorded in [the coherent complement capacity calculation](core-coherent-complement-capacity.md).

## Native macro heat from the original source

This section gives a source-level way to introduce genuine macro Dirichlet domains. The error is an operator norm before the source count, and the full covariance between labels is retained. It does not replace a cutoff heat kernel by a Dirichlet heat kernel in trace order.

### Interior wave comparison

Let $H_J\ge0$ be the actual physical constant-band Hamiltonian on its original native domain $\Omega_0$, with principal part $-h^2\Delta$. Let $\Omega\subset\Omega_0$ be an invariant open subdomain and $H_{\Omega,J}$ its actual Dirichlet form restriction. Suppose $D\subset\Omega$ has distance at least $\ell>0$ from the added boundary $\Omega_0\setminus\Omega$. Write $E_\Omega$ for extension by zero from the subdomain.

The wave operators agree on data supported in $D$ until the wave reaches that boundary:

\[
\bigl[\cos(u\sqrt{H_J})-E_\Omega\cos(u\sqrt{H_{\Omega,J}})E_\Omega^*\bigr]P_D=0,
\qquad |u|<\ell/h.
\tag{W1}
\]

Here $P_D=M_{\mathbf1_D}$. This is local finite propagation for the second-order matrix wave equation, not a choice of a Dirichlet self-adjoint supercharge. One can prove it on compact coordinate regions by the energy identity with a moving cutoff; the principal symbol has propagation speed $h$, and locally bounded matrix zeroth-order terms enter only a Gronwall factor. Zero exterior energy remains zero. Both realizations obey the same equation in the common interior and have the same initial data, so local uniqueness gives (W1). Form exhaustion extends the statement to the native realization. Invariant cutoffs preserve the Gauss subspace, and a constant spin band does not change the propagation speed.

The spectral identity

\[
e^{-\beta H}=\frac1{\sqrt{4\pi\beta}}
\int_{\mathbb R}e^{-u^2/(4\beta)}\cos(u\sqrt H)\,du
\tag{W2}
\]

and contraction of the cosine for nonnegative $H$ give

\[
\boxed{
\left\|\bigl(e^{-\beta H_J}
-E_\Omega e^{-\beta H_{\Omega,J}}E_\Omega^*\bigr)P_D\right\|
\le2\operatorname{erfc}\!\left(\frac{\ell}{2h\sqrt\beta}\right).
}
\tag{W3}
\]

Consequently a source factor $T$ whose range is supported in $D$ satisfies

\[
\left\|T^*e^{-\beta H_J}T
-T^*E_\Omega e^{-\beta H_{\Omega,J}}E_\Omega^*T\right\|
\le2\|T\|^2\operatorname{erfc}\!\left(\frac{\ell}{2h\sqrt\beta}\right).
\tag{W4}
\]

The right side shifts a spectral-counting threshold. It is not multiplied by a Fock-space dimension. For $d=N^2-1$, $h=d^{-1}$, $\beta=td$, $\ell\asymp x/\sqrt N$, and $t\asymp1/x$, the exponent in this error is $-cNx^3$. Such an error is sufficient at a fixed or polynomially small source threshold.

### Normalized heat reference frame

The current source calculation supplies a useful companion estimate. Let real invariant Lipschitz multipliers $\chi_j$ satisfy

\[
\sum_j\chi_j^2=1,
\qquad L^2=\left\|\sum_j|\nabla\chi_j|^2\right\|_\infty<\infty.
\tag{W5}
\]

For the actual global canonical slow charge $S$, the commutator is $[S,\chi]=-ihc(d\chi)$ with a fixed principal-symbol norm bound. The isometry $J_\chi u=(\chi_ju)_j$ has

\[
J_\chi^*S_{\rm diag}J_\chi=S,
\qquad
\|(1-J_\chi J_\chi^*)S_{\rm diag}J_\chi\|\le C hL.
\tag{W6}
\]

The first identity uses $\sum_j\chi_jd\chi_j=0$. In the unitary compression expansion, the first-order off-diagonal contribution vanishes. Two Duhamel integrals therefore bound the compressed unitary error by $C u^2h^2L^2$. Integrating against the Gaussian in (W2) gives

\[
\boxed{
\left\|\sum_j\chi_j e^{-\beta H_J}\chi_j-e^{-\beta H_J}\right\|
\le C\beta h^2L^2.
}
\tag{W7}
\]

For a genuine constant-band form restriction, write the closed operator $A=SP_J$ from the band space into the original physical space, so $H_J=A^*A$. The self-adjoint Dirac dilation $\begin{psmallmatrix}0&A^*\\A&0\end{psmallmatrix}$ has the same bounded spatial commutator, and its square has $H_J$ as a diagonal block. Thus (W7) applies to the actual band Hamiltonian as well. The complete current-batch source proof and normalized row construction are recorded in [the coherent complement capacity calculation](core-coherent-complement-capacity.md); they are accepted here at their stated scope.

If each $\chi_j$ has support at distance at least $\ell$ from the added boundary of a genuine invariant $\Omega_j$, then (W3) and $\sum_j\chi_j^2=1$ imply

\[
\boxed{
\left\|\mathcal A_{\beta}^{\rm macro}-e^{-\beta H_J}\right\|
\le C\beta h^2L^2
+2\operatorname{erfc}\!\left(\frac{\ell}{2h\sqrt\beta}\right),
\quad
\mathcal A_{\beta}^{\rm macro}
=\sum_j\chi_jE_j e^{-\beta H_{\Omega_j,J}}E_j^*\chi_j.
}
\tag{W8}
\]

The sum in (W8) costs no number-of-labels factor: each localized boundary error has quadratic-form magnitude at most the same scalar times $\chi_j^2$, and those weights sum to the identity.

### Actual component-gap frame

A concrete canonical construction uses one ordinary child's Hermitian spatial component $B_1$. Define $a(B_1)=\operatorname{dist}(0,\operatorname{spec}B_1)$, which is $1$-Lipschitz in Hilbert–Schmidt distance. For a gap scale $g>0$, choose a smooth scalar transition $\theta$ that is zero on $a\le g/2$ and $\pi/2$ on $a\ge g$. Put

\[
\chi_{\rm good}=\sin\theta(a),\qquad
\chi_{\rm bad}=\cos\theta(a),\qquad |\theta'|\le C/g.
\tag{W9}
\]

Split the good multiplier further by the positive spectral rank $k$. This rank is locally constant wherever $\chi_{\rm good}$ is nonzero, and the zero plateau makes the rank boundaries harmless. The resulting frame consists of the good rank labels and the single bad label; it obeys $L^2\le C/g^2$. It contains no choice of a Grassmannian net.

Take the actual domains

\[
\Omega_{{\rm good},k}=\{a(B_1)>g/4,\ \operatorname{rank}\mathbf1_{(0,\infty)}(B_1)=k\},
\qquad
\Omega_{\rm bad}=\{a(B_1)<2g\}.
\tag{W10}
\]

Their intersections with the original native domain are understood. The good support has buffer at least $g/4$, and the bad support has buffer at least $g$. All domains and multipliers are gauge invariant, and the bad component is retained. At $g\asymp x/\sqrt N$ and $\beta\asymp d/x$, (W8) yields

\[
\|\mathcal A_\beta^{\rm macro}-e^{-\beta H_J}\|
\le\frac{C}{Nx^3}+C e^{-cNx^3}.
\tag{W11}
\]

Further genuine scalar cutoffs can be added only with their actual summed gradient bound and buffers included. A regularity or fast-width cutoff is not supplied automatically by (W9).

### Preserved source covariance and count

Let the original source factor be $T$ and $C=TT^*$. The new reference factor is $T_{\rm macro}=J_\chi T$, with covariance

\[
C_{\rm macro}=J_\chi C J_\chi^*,
\qquad (C_{\rm macro})_{jj'}=\chi_j C\chi_{j'}.
\tag{W12}
\]

Every off-diagonal label block remains present. The reference heat acts diagonally on the new label space, but that does not diagonalize the source covariance. If $\delta_\beta$ is the right side of (W8), then

\[
\left\|T^*e^{-\beta H_J}T
-T_{\rm macro}^*\operatorname{diag}(e^{-\beta H_{\Omega_j,J}})T_{\rm macro}\right\|
\le\|T\|^2\delta_\beta.
\tag{W13}
\]

Thus the original counting threshold $r$ is replaced by $r-\|T\|^2\delta_\beta$ before taking a trace or a higher trace power. The same argument applies within the normalized actual Casimir analysis frame, since its constant spin multipliers commute with the scalar frame and its squared weights sum to at most the identity.

There is also a legal temperature reduction. If the original source transport uses inverse-mass time $\beta_m$ and $\beta\le\beta_m$, nonnegativity gives $e^{-\beta_mH_J}\le e^{-\beta H_J}$. The short-time source capacity is therefore an upper comparison at the original positive retention threshold. No new mass-form localization estimate is required for the reference frame (W9). This reduction is used before (W8), so its small boundary error is evaluated at the short heat time.

These statements give an actual native macrochart entrance for the original source. They do not yet bound the heat of the good macrochart by a scalar product of two ordinary physical child heat traces, and they do not eliminate the bad branch. Those are separate quantum-capacity problems.

## Exact ordinary child scaling

Write the actual native Hamiltonian in the convention
\[
 H_N=-d_N^{-2}\Delta
 +\frac{d_N}{N}\sum_{i<j}\|[y_i,y_j]\|^2
 +\delta_N Q(A_y),
 \quad d_N=N^2-1,\quad\delta_N=(Nd_N)^{-1/2},
\tag{C12}
\]
where every positive one-body slot \(\nu\) contributes the two eigenvalues \(\pm\nu\) to \(Q\). For Majoranas satisfying \(\{c_a,c_b\}=2\delta_{ab}\),
\(Q(A)=(i/2)c^{\mathsf T}Ac\).

Let $N=m+n$, $m,n\ge2$, and define the normalized central block scalar

\[
D=\sqrt{\frac n{mN}}I_m\oplus-\sqrt{\frac m{nN}}I_n.
\]

The real adjoint space splits orthogonally as
\[
 \mathfrak{su}(N)=
 \mathfrak{su}(m)\oplus\mathfrak{su}(n)
 \oplus\mathbb R D\oplus\mathcal W,
 \qquad\dim_{\mathbb R}\mathcal W=2mn.
\tag{C13}
\]
The full fermion space consequently has the graded tensor factorization
\[
 \mathcal F_N\simeq
 \mathcal F_m\widehat\otimes\mathcal F_n
 \widehat\otimes\mathcal F_{\rm rel}
 \widehat\otimes\mathcal F_{\rm cross},
\quad
 \dim\mathcal F_{\rm rel}=2^8,
 \quad\dim\mathcal F_{\rm cross}=2^{16mn}.
\tag{C14}
\]
All child Fock states are present.

For either child size \(k\in\{m,n\}\), the child terms of the parent operator, acting on its block variable \(z\), are exactly unitarily equivalent to
\[
 s_{N,k}H_k,
\qquad
 \lambda_{N,k}=\left(\frac Nk\right)^{1/6}
                    \sqrt{\frac{d_k}{d_N}},
\qquad
 s_{N,k}=\frac{d_k}{d_N}\left(\frac kN\right)^{1/3},
 \qquad z=\lambda_{N,k}\widetilde z.
\tag{C15}
\]
The inherited child domain is rescaled by the same \(\lambda_{N,k}\). This identity follows by matching the kinetic, quartic, and linear Clifford coefficients; the relation \(\delta_N=d_N^{-1}\sqrt{d_N/N}\) makes all three matches consistent.

At parent inverse temperature \(td_N\), the ordinary child heat time is therefore
\[
 t_k=t\left(\frac kN\right)^{1/3},
 \qquad td_Ns_{N,k}=t_kd_k.
\tag{C16}
\]
Equations (C14)--(C16) specify the full child factors that a quantum estimate must retain.

## Native macrochart quantum comparison with retained child heat

This note gives a genuine form comparison for a Dirichlet macrochart of the actual Hamiltonian. It retains the principal gauge-slice kinetic square, both complete child Fock factors, and the residual Gauss constraint. A reference heat bound then separates the physical child product from an explicit excited-normal fallback involving full kinematic child heat. Transfer from an original source to this native macrochart is a separate step.

### Operator and macrochart

Put
\[
 d=N^2-1,\quad h=d^{-1},\quad a_N=d/N,
 \quad\delta_N=(Nd)^{-1/2},\quad N=m+n,
 \quad q=\sqrt{N/(mn)}.
\tag{B1}
\]
The actual differential expression is
\[
 H_N=-h^2\Delta+a_N\sum_{i<j}\|[y_i,y_j]\|^2
       +\delta_NQ(A_y).
\tag{B2}
\]
The Clifford convention is that a positive one-body slot \(\nu\) contributes \(\pm\nu\) to \(Q\). The accepted bounds used below are
\[
 \|\delta_NQ(A_y)\|\leq8\sqrt2|y|,
 \qquad C_F\leq24Nd.
\tag{B3}
\]

Let \(D\) be the normalized scalar block matrix defined above in the exact child-scaling calculation. On a chart in which \(y_1\) has two separated spectral clusters of sizes \(m,n\), use their spectral projectors to write
\[
 y_i=r_iD+z_i+W_i,
\tag{B4}
\]
where \(z_i\in\operatorname{Herm}_0(m)\oplus\operatorname{Herm}_0(n)\), \(W_i\) is off diagonal, and \(W_1=0\). The latter is a gauge coordinate choice. It is not a physical normal Dirichlet wall.

Consider a gauge-invariant native Dirichlet domain whose slice lies in
\[
 X<R=|r|<2X,\qquad r_1>\theta R,
 \qquad |z|^2+|W|^2<r_0^2,
\tag{B5}
\]
and in the absolute operator cuts
\[
 \tau(z)<M_zr_0/\sqrt N,
 \qquad\tau(W)<M_Wr_0/\sqrt N.
\tag{B6}
\]
Here \(0<\theta<1\), and the constants \(M_z,M_W\) are fixed. Such absolute cuts have an open buffer around \(W=0\); a homogeneous condition \(\tau(W)\lesssim|W|/\sqrt N\) would not have that property.

Define
\[
 g_0=q\theta X-2M_zr_0/\sqrt N>0,
 \qquad M_*=(1+\theta^{-1})M_z+M_W.
\tag{B7}
\]
The cluster Sylvester operator
\(T=L_{r_1D_m+z_1^m}-R_{r_1D_n+z_1^n}\)
satisfies \(T\geq g_0I\). Write
\[
 U_{\rm child}=\frac{a_N}{2}\sum_{i<j}\|[z_i,z_j]\|^2\leq u.
\tag{B8}
\]
The cuts already imply \(u\leq M_z^2r_0^4\), so a separate child-potential assumption is unnecessary if that larger value is used.

All comparisons first hold on the actual Gauss-equivariant form domain. A constant gauge-invariant fermion-band compression inherits them by form restriction. Enlargement to the full fermion space is made explicitly only when taking a reference upper bound.

### Exact density cancellation

The slice density is \(J=\det(T)^2\). Its positive square root is harmonic in the full trace-free block-diagonal \(y_1\) variable:
\[
 \Delta_{y_1^{\rm block}}\sqrt J=0.
\tag{B9}
\]
For a direct derivation, let \(a,b\) denote the eigenvalues of the two blocks and let \(D_0=\Delta_m(a)\Delta_n(b)\). The radial block-matrix Laplacian is
\(D_0^{-1}\Delta_{a,b}(D_0\,\cdot)\), and
\[
 D_0\sqrt J=\Delta_N(a,b),\qquad\Delta_{a,b}\Delta_N=0.
\tag{B10}
\]
The last identity follows because the Laplacian is antisymmetric of degree two below the minimal nonzero antisymmetric polynomial. The common scalar direction annihilates \(\sqrt J\), so total trace removal does not alter (B9). Internal block eigenvalue degeneracies are covered by polynomial continuation.

Consequently the unitary map \(\psi\mapsto\sqrt J\psi\) turns the weighted flat slice kinetic form into the flat one with exactly zero scalar correction. This is stronger than an \(O(X^{-2})\) lower bound.

### Actual kinetic comparison

For an orthonormal off-block Hermitian direction \(\delta\), let \(K_\delta\) be the skew-Hermitian generator solving
\([K_\delta,y_1]=\delta\). Thus \(\|K_\delta\|\) as a map of Hilbert--Schmidt spaces is at most \(g_0^{-1}\). The Cartesian derivative that changes only the off-block part of \(y_1\) acts on the slice as
\[
 \rho_*(K_\delta)
 -\sum_{j=2}^9\langle[K_\delta,y_j],\nabla_j\rangle.
\tag{B11}
\]
The full kinetic form is the flat slice derivative form plus the sum of the squares of (B11). These squares preserve the actual fermion gauge charge.

Using \([K,y_1]=r_1[K,D]+[K,z_1]\), write (B11) exactly as
\[
 P_\delta+R_\delta,
 \qquad P_\delta=-\sum_{j=2}^9\frac{r_j}{r_1}\partial_{W_j,\delta},
\tag{B12}
\]
where the derivative part of \(R_\delta\) uses
\[
 Z'_j=z_j+W_j-\frac{r_j}{r_1}z_1.
\tag{B13}
\]
The cuts give \(\tau(Z')\leq M_*r_0/\sqrt N\). The commutator estimate
\(\sum_j\|[K,Z'_j]\|^2\leq4\tau(Z')^2\|K\|^2\)
therefore bounds the derivative remainder map by \(2M_*r_0/(\sqrt N g_0)\). The charge remainder satisfies
\[
 \sum_\delta\|\rho_*(K_\delta)\psi\|^2
 \leq g_0^{-2}\langle\psi,C_F\psi\rangle.
\tag{B14}
\]
Neither term in (B11) differentiates \(y_1\), so the density flattening in (B9) commutes with these extra squares.

For \(\varepsilon>0\), define
\[
 \kappa=1-\varepsilon-
 \frac{8M_*^2r_0^2}{N\varepsilon g_0^2}>0.
\tag{B15}
\]
Applying \(\|P+R\|^2\geq(1-\varepsilon)\|P\|^2-
\varepsilon^{-1}\|R\|^2\), and separating the derivative and charge remainders, proves the genuine form inequality
\[
 K_{\rm actual}\geq
 \kappa h^2\left(-\Delta_{\rm slice}-\sum_\delta P_\delta^2\right)
 -E_K,
 \qquad E_K=\frac{48N}{d\varepsilon g_0^2}.
\tag{B16}
\]
There is no IMS localization in this inequality. In particular, it retains the leading extra square rather than discarding the part that is needed for the transverse frequency.

### Actual potential comparison

Set \(C_{ij}=[z_i,z_j]\). Orthogonality of block and off-block matrices gives
\[
 \sum_{i<j}\|[y_i,y_j]\|^2
 =\sum_{i<j}\|C_{ij}+[W_i,W_j]\|^2
 +\sum_{i<j}\|[r_iD+z_i,W_j]-[r_jD+z_j,W_i]\|^2.
\tag{B17}
\]
The first term retains the whole child quartic. From (B6) and (B8), its cross term costs at most
\[
 E_C=4M_W\sqrt u\,r_0^2.
\tag{B18}
\]
This is a scalar error on the native domain, not a deletion of child dynamics.

Write \(v=(r_2,\ldots,r_9)\). On the eight off-block spatial coordinates, the scalar-background quadratic potential is
\[
 P(r)=q^2(R^2I_8-vv^{\mathsf T}),\qquad
 P(r)\geq q^2\theta^2X^2I_8.
\tag{B19}
\]
The perturbation of its commutator map by \(z\) has squared norm at most \(8\tau(z)^2|W|^2\). Thus, for \(\zeta>0\), set
\[
 b=1-\zeta-
 \frac{8M_z^2r_0^2}{N\zeta q^2\theta^2X^2}>0.
\tag{B20}
\]
Then the second term of (B17), multiplied by \(a_N\), is bounded below by
\(b a_N\langle W,P(r)W\rangle\).

The full Clifford space splits as
\[
 \mathcal F_N=
 \mathcal F_m\widehat\otimes\mathcal F_n
 \widehat\otimes\mathcal F_{\rm rel}
 \widehat\otimes\mathcal F_{\rm cross},
 \qquad\dim\mathcal F_{\rm rel}=2^8.
\tag{B21}
\]
The two child Clifford terms are retained. The cross term induced by \(z\) and the mixing term induced by \(W\) cost at most
\[
 8\sqrt2(|z|+|W|)\leq16r_0.
\tag{B22}
\]
To pair the child kinetic coefficient \(\kappa\) with an ordinary supersymmetric child expression, replace its Clifford coefficient by \(\sqrt\kappa\,\delta_N\). This costs at most
\(8\sqrt2(1-\sqrt\kappa)r_0\).
Explicitly, for the combined child expression,
\[
 \kappa K+2U+2\Phi_{
 \rm child}
 =[\kappa K+2U+2\sqrt\kappa\Phi_{
 \rm child}]
 +2(1-\sqrt\kappa)\Phi_{
 \rm child}.
\]
Only the bracket has the ordinary-child dilation with factor
\(\kappa^{2/3}s_{N,k}\) and coordinate scale
\(\kappa^{1/6}\lambda_{N,k}\). The second term is the explicitly retained scalar error just stated.

Combining (B16)--(B22), the actual flattened Dirichlet form is bounded below by the following reference form on the same slice domain, minus \(E_0\):
\[
\begin{aligned}
 H_{\rm ref}={}&-\kappa h^2\Delta_r
 +H^{(\kappa)}_{{\rm child},m}
 +H^{(\kappa)}_{{\rm child},n}
 +H_{\rm normal}(r),\\
 E_0={}&\frac{48N}{d\varepsilon g_0^2}
 +4M_W\sqrt u\,r_0^2+16r_0
 +8\sqrt2(1-\sqrt\kappa)r_0.
\end{aligned}
\tag{B23}
\]
Here each child has kinetic coefficient \(\kappa h^2\), quartic coefficient \(a_N\), and Clifford coefficient \(\sqrt\kappa\delta_N\). The normal operator has kinetic matrix
\[
 \kappa h^2B(r),\qquad
 B(r)=I_8+vv^{\mathsf T}/r_1^2,
\tag{B24}
\]
potential matrix \(b a_NP(r)\), and the full cross Clifford term \(\delta_NQ_{\rm cross}(rD)\). All residual Gauss conditions remain imposed at this stage.

### Exact reference factor and residual Gauss

The identity
\[
 B(r)P(r)=q^2R^2I_8
\tag{B25}
\]
implies that the \(K=16mn\) bosonic normal oscillators have energy frequency \(\mu\delta_NqR\), where \(\mu=\sqrt{\kappa b}\). The cross fermion has \(K\) slots of frequency \(\delta_NqR\). The normal ground energy and shifted normal heat trace are therefore
\[
 -\Delta(R)=-K(1-\mu)\delta_NqR,
\quad
 F_0(R)=
 \left(\frac{1+e^{-2a(R)}}{1-e^{-2\mu a(R)}}\right)^K,
 \quad a(R)=td\delta_NqR=t\sqrt{d/(mn)}\,R.
\tag{B26}
\]

The normal ground is a singlet of the residual group
\(S(U(m)\times U(n))\). A direct representation check is useful here. With \(V=\operatorname{Hom}(\mathbb C^n,\mathbb C^m)\), the cross spin representation is
\[
 \Lambda(V\otimes\mathbb C^{16})\otimes(\det V)^{-8}.
\tag{B27}
\]
The ground fills the eight negative spin slots, contributing \((\det V)^8\), which cancels the second factor. The bosonic Gaussian is color invariant. Thus the ground is one dimensional and invariant for every \(r\); the relative Fock factor is also residual-group trivial.

This observation is necessary to distinguish physical and kinematic child heat. The residual Gauss law couples child charge to excited normal charge. One cannot replace the entire reference trace by a product of independently physical child traces. The ground contribution does have that product, while the excited contribution admits a full kinematic fallback.

Choose gauge-invariant child Dirichlet domains \(\mathcal D_m,\mathcal D_n\) containing the projections of the native slice domain; radius-\(r_0\) balls suffice. Enlarge the normal coordinate domain to its whole Euclidean space and the relative coordinate domain to
\(\mathcal R=\{X<R<2X,r_1>\theta R\}\). Zero extension and Dirichlet domain monotonicity justify this reference enlargement after (B23).

For \(k=m,n\), the exact rescaling is
\[
 \lambda_{N,k}^{(\kappa)}=
 \kappa^{1/6}(N/k)^{1/6}\sqrt{d_k/d},
 \qquad
 t_k=t\kappa^{2/3}(k/N)^{1/3}.
\tag{B28}
\]
Let \(Z_k^{G}\) and \(Z_k^{\rm kin}\) denote respectively the physical-Gauss and full-kinematic heat traces of the ordinary child expression at time \(t_kd_k\), on the rescaled domain \(\mathcal D_k/\lambda_{N,k}^{(\kappa)}\), with the complete child Fock space.

For the native macrochart heat, form comparison, followed by the operator-valued Golden--Thompson inequality in the nine relative coordinates, gives
\[
\boxed{\begin{aligned}
 \operatorname{Tr}_{G,J}e^{-tdH_{N,\Omega,J}}
 \leq{}&2^8 e^{tdE_0}
 \left(4\pi td\,\kappa h^2\right)^{-9/2}
 \int_{\mathcal R}e^{td\Delta(R)}
 \bigl[Z_m^GZ_n^G\\
 &\hspace{38mm}
 +Z_m^{\rm kin}Z_n^{\rm kin}(F_0(R)-1)\bigr],dr.
\end{aligned}}
\tag{B29}
\]
The fermion-band restriction \(J\) is enlarged away for this upper bound. The original Gauss restriction is retained through the comparison and through the ground contribution.

For clarity, the heat step uses \(A=-\kappa h^2\Delta_r\) and the operator-valued fiber \(B(r)=H_{{\rm child},m}^{(\kappa)}+H_{{\rm child},n}^{(\kappa)}+H_{\rm normal}(r)\). Golden--Thompson bounds the reference heat by the free relative diagonal kernel times \(\operatorname{Tr}_{\rm residual\,Gauss}e^{-tdB(r)}\), integrated in \(r\). The free Dirichlet diagonal is at most the displayed free-space diagonal. All operators commute with the residual group, so the same argument holds on its invariant subspace. Finite cutoffs followed by form limits justify the inequality for these unbounded fibers. Finally split the shifted normal heat into its invariant ground projection and a positive remainder. The ground gives \(2^8Z_m^GZ_n^G\); dropping the residual Gauss projection only on the positive remainder gives \(2^8Z_m^{\rm kin}Z_n^{\rm kin}(F_0-1)\). This proves (B29), rather than assuming an independently gauge-invariant child factorization.

### Closed negative-rate corollary for a shrinking residual

The same reference comparison proves a stronger conclusion for the actual native macrochart in (B5)--(B6) with
\[
 r_0=cX^{-1/2},\qquad t=A/X,
\tag{B30}
\]
where \(c>0\) is fixed and \(A\) is a sufficiently large fixed constant. This conclusion uses full kinematic child heat throughout; it does not require replacing the residual Gauss law by two independent child Gauss laws.

Let \(\ell=d_m+d_n=m^2+n^2-2\), \(s=\ell/d\), and retain the joint child ball \(B_{r_0}^{9\ell}\) when enlarging the reference domain. The child quartic is nonnegative and its reference Clifford term is at least \(-8\sqrt2r_0\). Dropping the Gauss projection, the free Dirichlet heat upper bound on this joint ball gives the exact finite inequality
\[
\begin{aligned}
 \operatorname{Tr}_{G,J}e^{-tdH_{N,\Omega,J}}
 \leq{}&
 2^{8\ell+8}e^{td(E_0+8\sqrt2r_0)}
 \frac{\bigl(d r_0^2/(4\kappa t)\bigr)^{9\ell/2}}
      {\Gamma(9\ell/2+1)}\\
 &\times
 \left(4\pi td\,\kappa h^2\right)^{-9/2}
 \int_{\mathcal R}
 \left(\frac{\cosh a(R)}{\sinh(\mu a(R))}\right)^{16mn}dr.
\end{aligned}
\tag{B31}
\]
The joint ball is a domain for the retained child differential operator; no factorization of that domain is assumed. The product-domain result (B29) and the joint-ball result (B31) are two valid reference enlargements of the same native form inequality.

With (B30), Stirling's formula shows that the child volume, free prefactor, and full child Fock dimension have normalized logarithm
\[
 s\left[8\log2+
 \frac92\log\left(\frac{ec^2}{18\kappa s A}\right)\right]
 +O\left(\frac{\log d}{d}\right).
\tag{B32}
\]
For all \(m,n\geq2\), one has \(2/5\leq s<1\). Once \(X\) is large, the parameters can be chosen with \(\kappa\geq1/2\) and \(\mu\geq1/2\). The thermal part of the normal factor has rate at most
\[
 \frac{16}{3}\left[
 \log(1+e^{-2\sqrt3A})-
 \log(1-e^{-\sqrt3A})\right],
\tag{B33}
\]
which tends exponentially to zero as \(A\) increases. Here
\(a(R)\geq A\sqrt{d/(mn)}\geq\sqrt3A\), and \(16mn/d\leq16/3\). The normal ground deficit and all scalar comparison errors have normalized logarithmic cost \(O(A X^{-3/2})\). The relative coordinate factor is only nine dimensional; its normalized logarithm is \(O((\log d+\log X)/d)\).

For an explicit sufficient choice, take
\[
 A\geq\max\left\{2,
 \frac{5ec^2}{18}
 \exp\left(\frac{8\log2+10}{9/2}\right)\right\}.
\tag{B34}
\]
Then the bracket in (B32) is at most \(-10\) for \(\kappa\geq1/2\), so (B32) contributes at most \(-4+o(1)\). The bound (B33) is less than one. Taking \(X\) sufficiently large controls the \(O(A X^{-3/2})\) error by one. Consequently there is a fixed \(\gamma>0\) such that, for sufficiently large matrix size and radius with \(\log X=o(d)\),
\[
 \boxed{\quad
 \operatorname{Tr}_{G,J}e^{-(Ad/X)H_{N,\Omega,J}}
 \leq e^{-\gamma d}.
 \quad}
\tag{B35}
\]
The constants depend on \(c,\theta,M_z,M_W\), and are uniform in the block sizes \(m,n\geq2\). Polynomial radius regimes satisfy the stated relative-coordinate condition. Adding a fixed spectral threshold \(E\) costs \(tE=AE/X\) in the normalized rate, so the negative rate persists for \(X\) sufficiently large at fixed \(E\).

This is a positive quantum result for the shrinking-residual macrobranch. It covers a buffered neighborhood of the two-block \(U\lesssim X^{-2}\) obstruction family when the operator-cut constants leave a strict margin. It is not a theorem that every configuration in the actual source complement lies in this branch.

### Error size and source-transfer limit

For fixed \(\theta,M_z,M_W\) and a fixed block fraction, take \(X\gg r_0\), and choose \(\varepsilon,\zeta\) proportional to \(r_0/X\). Then
\[
 1-\kappa+1-b=O(r_0/X),\qquad
 E_0+\sup_{\mathcal R}\Delta
 =O\left(r_0+\frac1{r_0X}+r_0^4\right).
\tag{B36}
\]
In particular, for \(r_0=X^{-1/2}\), the error is \(O(X^{-1/2})\), uniformly in \(N\). The relative integral is only nine dimensional. The normal excited factor in (B29) is explicit; it is not declared negligible without controlling it together with the kinematic child traces. At \(t\asymp X^{-1}\), its logarithm can still be of order \(d\).

Equation (B29) is a native Dirichlet macrochart theorem. It does not identify this heat with the original ambient heat localized to the same region. The separate wave-propagation source comparison proved in (W1)--(W13) may transfer it for a source whose range lies in a buffered interior, with the required threshold shift. The absolute operator cuts in (B6) permit buffers of order \(r_0/\sqrt N\); at \(r_0=X^{-1/2}\) and \(t\asymp X^{-1}\), their wave error is of order \(e^{-cN}\). This can serve a canonical or polynomial family of source branches, but no summation over exponentially many branches is justified here.

The remaining task for an actual-source conclusion is to identify the applicable macrochart branches and buffers and apply the source transfer. The shrinking-residual branch is closed by (B35); outside that branch, (B29) retains both the physical-child main term and the kinematic-child fallback for further control. No global eigenvalue or source-occupation assertion follows from this note alone.

## Entry of the obstruction into the actual source support

The low-commutator family below is not excluded merely by the support of the current outgoing source. Its direct large-block version has quadratic color radius of order $1/N$ and therefore does not by itself activate the outer high-frequency source. The actual source calculation supplies the following modification.

Add one genuinely peeled color whose scalar nine-vector carries a fixed positive fraction of the total norm. Compensate the total trace by an equal scalar shift on the remaining block. Inside that remaining ordinary block, retain the two macroscopic centers and all the internal residual matrices used in the entropy construction. The peeled scalar commutes with the bulk, and the compensating scalar shift changes none of its internal commutators. The outer gap and high-frequency condition can both be strict, with outer fast coordinate zero and a small open neighborhood still inside the corresponding strict source chart.

The full quadratic color radius then has only one critical-high color, while the bulk eigenvalues remain $O(1/N)$. Its critical rank is below the required order-$N^{2/3}$ window, so the critical-region mask vanishes on an open neighborhood. On the selected strict outer force branch, the scalar source force is nonzero near the zero outer-fast configuration. Therefore the outgoing source retains this ordinary two-macro-block support; its normalized analysis is not a support deletion.

This is the current-batch support conclusion of [the coherent complement capacity calculation](core-coherent-complement-capacity.md). It is deliberately a support statement: no uniform lower bound on the fully selected and vacuum-contracted source density is asserted. The actual density may still supply a useful quantitative weight. The conclusion needed here is that support alone does not eliminate the internal quotient entropy, so its child quantum heat must remain in a capacity estimate.

## Degenerate-block obstruction to a low-commutator orbit cover

For any fixed $u_0>0$, the conditions $|y|=x$ and $U(y)\le u_0$ do not permit an orbit-tube covering whose extra entropy is less than $(8p-11/2)\log x$ per $d=N^2-1$, uniformly in $N$, at radius $\eta\asymp x^{-p}$ for any fixed $p>11/16$. A fixed unbalanced block decomposition supplies a counterexample to that covering requirement. The same conclusion holds for the stronger bound $U(y)\le Cx^{-2}$.

This is an obstruction to the stated geometric covering budget. It is not a lower bound on the quantum heat trace and does not establish global spectral occupation.

### Convention and construction

All matrices are Hermitian and globally traceless, and
\[
|y|^2=\sum_{i=1}^9\operatorname{Tr}(y_i^2),\qquad
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad
\tau(y)=\left\|\sum_{i=1}^9y_i^2\right\|_{\rm op}^{1/2}.
\]
In particular the commutator sum is over $i<j$, not ordered pairs.

Let $N=m+n$, with $m,n\ge2$, and put
\[
\ell=m^2+n^2-2,\qquad
\mathcal E=\operatorname{Herm}_0(m)\oplus\operatorname{Herm}_0(n).
\]
Here $\mathcal E$ is embedded as a block-diagonal subspace of $\operatorname{Herm}_0(N)$ and has real dimension $\ell$. Define the normalized central block scalar
\[
T=\begin{pmatrix}aI_m&0\\0&bI_n\end{pmatrix},
\quad
a=\sqrt{\frac n{mN}},\qquad
b=-\sqrt{\frac m{nN}},\qquad |T|=1,
\]
and
\[
c=\sqrt{\max(m/n,n/m)},\qquad
\|T\|_{\rm op}=c/\sqrt N.
\]
For $B=(B_1,\ldots,B_9)\in\mathcal E^9$ with $|B|\le r<x$, set
\[
s_B=\sqrt{x^2-|B|^2},\qquad
Y_i(B)=B_i\ (i<9),\qquad
Y_9(B)=s_BT+B_9.
\]
Since each block of every $B_i$ is traceless, $T$ is orthogonal to $B_9$. Therefore
\[
|Y(B)|=x.
\]
Moreover $T$ commutes with the whole block algebra, so all commutators of $Y(B)$ are exactly those of $B$:
\[
[Y_i(B),Y_j(B)]=[B_i,B_j]. \tag{E1}
\]
The large radius is carried by a commuting block scalar; the noncommuting internal variables do not have to shrink as $x^{-1}$.

### A large operator-regular subset

There is a subset
\[
\mathcal S_r=\left\{B\in\mathcal E^9:|B|\le r,
\ \max_i\|B_i\|_{\rm op}\le\frac{8|B|}{\sqrt N}\right\}
\]
with
\[
|\mathcal S_r|\ge\frac12\operatorname{Vol}B_r^{9\ell}. \tag{E2}
\]
The constants are uniform over $N\ge4$ and $m,n\ge2$.

Here is an elementary proof. Let $G$ be a standard real Gaussian in the Hilbert–Schmidt space $\mathcal E^9$, of dimension $q=9\ell\ge3N^2$. For a unit vector $v$ in a block of size $j$, the real Gaussian $v^*G_iv$ has variance $1-1/j\le1$. A $1/4$-net of the complex unit sphere has cardinality at most $9^{2j}$, and for Hermitian $A$,
\[
\|A\|_{\rm op}\le2\max_{v\text{ in the net}}|v^*Av|.
\]
Thus a union bound over the nine matrices and two blocks gives
\[
\mathbb P\left(\max_i\|G_i\|_{\rm op}>8\sqrt N\right)
\le36\exp[-(8-2\log9)N].
\]
The elementary Gaussian lower-tail bound yields
\[
\mathbb P(|G|<N)\le e^{-q/16}\le e^{-3N^2/16}.
\]
For $N\ge4$ the sum of the two displayed failure probabilities is less than $1/2$. On their complement,
\[
\max_i\|G_i\|_{\rm op}\le8|G|/\sqrt N.
\]
This condition depends only on the Gaussian direction. Rotational invariance of that direction, followed by radial integration, proves (E2).

On $\mathcal S_r$,
\[
\tau(B)\le\frac{24|B|}{\sqrt N}.
\]
For arbitrary Hermitian $B_i$, writing $S=\sum_iB_i^2$ gives
\[
\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2
\le2\operatorname{Tr}(S^2)
\le2\|S\|_{\rm op}\operatorname{Tr}S
=2\tau(B)^2|B|^2.
\]
Together with (E1), this proves the explicit potential estimate
\[
\boxed{\quad U(Y(B))\le576\frac d{N^2}|B|^4\le576r^4.\quad} \tag{E3}
\]
Thus $r=(u_0/576)^{1/4}$ suffices for the fixed-potential bound.

### Full gauge equivalence reduces to block gauge equivalence

For tuples of matrices, use the quotient metric
\[
\operatorname{dist}_{U(N)}(y,z)
=\inf_{g\in U(N)}|y-gzg^*|.
\]
Assume $x\ge32r$. For any $B,C\in\mathcal S_r$, the following uniform comparison holds:
\[
\boxed{\quad
\operatorname{dist}_{U(m)\times U(n)}(B,C)
\le C_c\operatorname{dist}_{U(N)}(Y(B),Y(C)),
\quad C_c=1+4\sqrt2(c+1).
\quad} \tag{E4}
\]
The comparison holds without requiring $\eta\sqrt N/x$ to be small.

To prove it, choose $g$ with
\[
|Y(B)-gY(C)g^*|=\delta.
\]
Such a minimizer exists by compactness. Let $A_B=Y_9(B)$ and $A_C=Y_9(C)$. Since $s_B,s_C\ge x/2$, the spectrum of the first block of $A_B$ is separated from that of the second block of $A_C$ by at least
\[
a s_B-b s_C-\|B_9\|_{\rm op}-\|C_9\|_{\rm op}
\ge\frac{x-16r}{\sqrt N}\ge\frac{x}{2\sqrt N}.
\]
The reverse pair of blocks has the same separation. Diagonalizing the two Hermitian blocks in the Sylvester expressions for the off-diagonal blocks of $A_Bg-gA_C$ therefore gives
\[
\|g_{mn}\|_{\rm HS}^2+\|g_{nm}\|_{\rm HS}^2
\le\frac{4N\delta^2}{x^2}. \tag{E5}
\]
Replace the two diagonal blocks of $g$ by unitary polar factors, completing them arbitrarily on their kernels, and call the resulting block-diagonal unitary $w$. If $A$ is a diagonal block and $W$ its unitary polar factor, then
\[
\|A-W\|_{\rm HS}^2
=\sum_j(1-s_j(A))^2
\le\sum_j(1-s_j(A)^2).
\]
Unitarity of $g$ identifies the last quantity with the squared Hilbert–Schmidt norm of the corresponding off-diagonal block. Consequently (E5) implies
\[
\|g-w\|_{\rm HS}\le\frac{2\sqrt{2N}\,\delta}{x}. \tag{E6}
\]
For any tuple $Z$ and unitaries $g,w$,
\[
|gZg^*-wZw^*|\le2\tau(Z)\|g-w\|_{\rm HS}.
\]
The column-operator triangle inequality gives
\[
\tau(Y(C))\le s_C\|T\|_{\rm op}+\tau(C)
\le\frac{cx+24r}{\sqrt N}
\le\frac{(c+1)x}{\sqrt N}.
\]
Combining these inequalities yields
\[
|Y(B)-wY(C)w^*|\le C_c\delta.
\]
Finally, $w$ commutes with $T$, and the block-traceless part is orthogonal to $T$. Hence
\[
|B-wCw^*|\le|Y(B)-wY(C)w^*|,
\]
which proves (E4).

### Quantitative quotient entropy

Let $L_\eta$ be the number of full $U(N)$-orbit tubes of radius $\eta$ needed to cover $Y(\mathcal S_r)$. Their centers may be arbitrary configurations. If such a tube meets the set, choose one point $Y(C)$ of the intersection. Any other point $Y(B)$ in that intersection has quotient distance at most $2\eta$ from $Y(C)$. By (E4), its internal tuple lies within block-gauge distance
\[
\rho=2C_c\eta
\]
from $C$.

The conjugation action of $U(m)\times U(n)$ can be represented by exponentials of block-traceless Hermitian logarithms of operator norm at most $2\pi$: subtract the mean eigenphase from each principal Hermitian logarithm, which changes its unitary only by a block scalar phase. This logarithm space has real dimension exactly $\ell$. Its operator-norm ball has a $\delta$-net of size at most $(1+4\pi/\delta)^\ell$, by the usual disjoint norm-ball volume argument. Conjugation of a tuple of norm at most $r$ is $2r$-Lipschitz in the operator norm of the unitary. Therefore a block-gauge orbit has a $\rho$-net with at most
\[
\left(1+\frac{8\pi r}{\rho}\right)^\ell
\]
points. Its $\rho$-tube is covered by that many ordinary balls of radius $2\rho$ in $\mathcal E^9$.

Using (E2), comparison of ordinary Euclidean volumes now proves the finite bound
\[
\boxed{\quad
L_\eta\ge\frac12
\left(\frac r{2\rho}\right)^{9\ell}
\left(1+\frac{8\pi r}{\rho}\right)^{-\ell},
\qquad\rho=2C_c\eta.
\quad} \tag{E7}
\]
If $\rho\le r$, this simplifies to
\[
\boxed{\quad
\log L_\eta\ge
8\ell\log\frac r\eta
-\ell\left[8\log(2C_c)+9\log2+\log(1+8\pi)\right]
-\log2.
\quad} \tag{E8}
\]
Every constant in (E8) is independent of $N$ when the two block fractions stay in a fixed compact subinterval of $(0,1)$. This proves the full $8\ell$ quotient-entropy exponent by a direct volume estimate, without appealing to a generic-dimension argument.

### Fixed potential and unbalanced block

Take $m/N\to\alpha\in(0,1)$, with both block sizes at least two. Then
\[
\frac\ell d\longrightarrow
\kappa_\alpha=\alpha^2+(1-\alpha)^2.
\]
For $\eta=x^{-p}$ and fixed $r>0$, (E8) implies, uniformly in the matrix size up to the displayed exact factor $\ell/d$,
\[
\frac1d\log L_\eta\ge
8\frac\ell d\,p\log x-O_{\alpha,u_0}(1).
\]
The leading large-$N$ coefficient is $8\kappa_\alpha p$.

Balanced blocks give coefficient $4p$, already exceeding the proposed budget $8p-11/2$ whenever $p<11/8$. For arbitrary fixed $p>11/16$, choose a fixed unbalanced fraction $\alpha$ such that
\[
16p\alpha(1-\alpha)<\frac{11}{2}.
\]
Then
\[
8\kappa_\alpha p>8p-\frac{11}{2}.
\]
Such a fraction exists for every fixed $p$, by choosing $\alpha$ sufficiently close to one. It remains fixed as $N$ and $x$ grow, so all constants in (E8) remain uniform in $N$. Hence the desired extra-entropy bound cannot hold for the general low-potential set.

### Core scaling

For the stronger hypothesis $U(y)\le Cx^{-2}$, choose
\[
r=r_0x^{-1/2},\qquad r_0=(C/576)^{1/4}.
\]
The same proof applies. For $p>11/16$ one has $p>1/2$, so the condition $2C_c\eta\le r$ holds for all sufficiently large $x$. Formula (E8) becomes
\[
\frac1d\log L_\eta\ge
8\frac\ell d\left(p-\frac12\right)\log x-O_{\alpha,C}(1). \tag{E9}
\]
Balanced blocks already exceed the proposed budget for
\[
\frac{11}{16}<p<\frac78.
\]
For every fixed $p>11/16$, an unbalanced fraction can instead be chosen so that
\[
16\left(p-\frac12\right)\alpha(1-\alpha)<\frac32.
\]
This gives
\[
8\kappa_\alpha\left(p-\frac12\right)>8p-\frac{11}{2}.
\]
The limiting excess as $\alpha\to1$ is $3/2$ times $\log x$ per $d$. Thus even the $x^{-2}$ potential bound does not remove this obstruction.

### Operator-norm constraint

The literal optional condition $\tau(y)\le M/\sqrt N$ implies
\[
x^2=\operatorname{Tr}\sum_i y_i^2\le N\tau(y)^2\le M^2.
\]
If $M$ is fixed independently of $x$, there is no $x\to\infty$ family under that condition. The radius-compatible condition is $\tau(y)\le Mx/\sqrt N$, or equivalently the original $M$ must grow proportionally to $x$.

For the constructed family,
\[
\boxed{\quad
\tau(Y(B))\le\frac{cx+24r}{\sqrt N}.
\quad} \tag{E10}
\]
Therefore any fixed scaled regularity constant $M>c$ admits the entire obstruction once $x\ge24r/(M-c)$. Balanced blocks have $c=1$, so any $M>1$ permits the balanced obstruction for sufficiently large $x$. The unbalanced construction needs $M>\sqrt{\max(\alpha/(1-\alpha),(1-\alpha)/\alpha)}$. Consequently the assertion for every fixed $p$ allows a correspondingly large fixed regularity constant; it does not claim that every arbitrarily prescribed $M$ permits every unbalanced fraction.

### Consequence and limit

The geometric source of the entropy is an exactly degenerate large commuting background. It leaves a full block matrix algebra available for internal motion. The low-potential condition controls the size of that internal motion through $r^4$, while the orbit quotient retains $8\ell$ real dimensions. Neither fixed positive $u_0$ nor $U\lesssim x^{-2}$ alone reduces this entropy enough for the stated tube-counting budget.

This result rules out that uniform cover estimate under only the stated hypotheses. It does not rule out additional information that excludes large nearly degenerate blocks, a different quantum estimate for those blocks, or a more efficient argument that does not add the same single-tube bound over such a cover. No global heat, eigenvalue, or source-occupation assertion is made here.

## Current conclusion and remaining gap

The source-level comparison (W13) and the native negative-rate estimate (B35) are compatible: a normalized source branch supported in a buffered interior of the stated shrinking-residual macrochart inherits its native heat comparison with an explicit operator-norm threshold loss. The component-gap frame supplies a canonical gap entrance; further residual and operator cuts require their own actual buffers and summed gradient bounds. The full cross-label covariance remains part of the source. No cover entropy is needed for a single canonical branch.

The entropy theorem shows why an extensive internal block algebra cannot be replaced by an inexpensive orbit net, even under the stated small-quartic bound. The negative-rate corollary shows that the actual quantum heat of a buffered shrinking-residual macrobranch can nevertheless be small. These conclusions are consistent because the latter retains its child kinetic operator, finite-volume factor, all child fermions, and its normal oscillator cancellation.

What is not proved is a normalized covering or weighted decomposition of the entire actual outgoing-source complement by such favorable macrobranches, with its fallback controlled at the original source threshold. A low quartic bound alone does not imply the shrinking-residual geometry; the actual source density could also provide additional weight, but no sufficient bound on it is established here. The global finite-mass accumulation question therefore remains unresolved. This batch is frozen at this point; no further research is running under this branch.
