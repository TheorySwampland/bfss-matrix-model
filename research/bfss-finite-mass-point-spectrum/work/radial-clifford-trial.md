# A physical radial Clifford trial

Status: an unconditional finite-rank Dirichlet trial inequality obtained from the actual BFSS zero state. The complete radial Clifford orbit has a uniformly conditioned Gram block of dimension at least 11264. Every word energy is bounded by a truncated radial spinor derivative, a cutoff derivative, and an inverse-radius term, with constants independent of rank. The needed radial derivative and cutoff ratios at the natural radius remain unproved. Written 2026-10-12. This records the derivation and has not received a separate independent review.

## Result

Let $N\geq2$, $d=N^2-1$, $D=9d$, and let $\Omega=\Omega_N$ be the accepted normalized physical BFSS zero state. Let $r=|X|$, and choose a real radial $\chi\in C_c^\infty((0,R))$ with $\|\chi\Omega\|>0$. Thus the cutoff is supported a positive distance from both the origin and the boundary of $B_R$. Define

$$
C_\alpha(X)=\frac{\sqrt2\,c_\alpha(X)}r,
\qquad
\mathscr T=\partial_r+\frac{D-1}{2r},
\qquad \alpha=1,\ldots,16,
\tag{1}
$$

where $c_\alpha$ is the actual charge symbol evaluated at $X$. Put

$$
\begin{aligned}
m&=\|\chi\Omega\|^2,\\
s&=\sqrt2\left\|\chi\mathscr T\Omega+\frac{\chi'}2\Omega\right\|,\\
b&=\|\chi'\Omega\|,\\
c&=\|\chi\Omega/r\|.
\end{aligned}
\tag{2}
$$

All norms are ambient $L^2$ norms, with the physical equivariance condition retained. All quantities are truncated and finite. No untruncated moment or tail estimate is used.

For an increasing subset $I\subset\{1,\ldots,16\}$ let $C_I$ be the corresponding ordered product, with $C_\varnothing=I$. Every vector $\chi C_I\Omega$ belongs to the physical Dirichlet form domain in $B_R$. If $\ell=|I|$, then

$$
\boxed{
q_H[\chi C_I\Omega]^{1/2}
\leq
\ell s+\frac{\ell+1}{\sqrt2}b
+\frac{43}{2}\ell(\ell-1)c.
}
\tag{3}
$$

The $65536$-by-$65536$ Gram matrix of this family has at least $11264$ eigenvalues greater than or equal to $m$. In particular, the family contains a well-conditioned space large enough for Dirichlet min--max. If $\lambda_k^D(R)$ denotes the $k$th physical Dirichlet eigenvalue, counted with multiplicity and both fermion parities included, then

$$
\boxed{
\lambda_{256}^D(R)
\leq
\frac{1}{11009m}
\sum_{\ell=0}^{16}\binom{16}{\ell}
\left(
\ell s+\frac{\ell+1}{\sqrt2}b
+\frac{43}{2}\ell(\ell-1)c
\right)^2.
}
\tag{4}
$$

The simpler consequence

$$
\boxed{
\lambda_{256}^D(R)
\leq
\frac{65536}{11009m}
\left(16s+\frac{17}{\sqrt2}b+5160c\right)^2
}
\tag{5}
$$

is sufficient for the scaling discussion below. The constants are not optimized. These bounds require no spatial Gram anisotropy. They do not prove that their right sides are $O(1/N)$ at the natural radius.

## Convention and domain

Use the charge normalization in [the accepted threshold manuscript, section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex), particularly `prop:square`, `alg:symbol`, `lem:domains`, and `prop:singlet-parity`. Its authority is fixed by [the input register](../input/README.md). The color space is the real Euclidean space of traceless Hermitian matrices, with inner product $\langle X,Y\rangle=\operatorname{Tr}(XY)$ and real bracket $[X,Y]=(XY-YX)/i$. A color index $A$ refers to an orthonormal basis of this space. Write

$$
\{\theta_\alpha^A,\theta_\beta^B\}
=\delta^{AB}\delta_{\alpha\beta}I,
\qquad
\theta^A(v)=\sum_\alpha\theta_\alpha^A v_\alpha.
\tag{6}
$$

The $\gamma^i$, $i=1,\ldots,9$, are real symmetric $16$-by-$16$ Euclidean gamma matrices. For increasing $I$, $\gamma^I$ denotes their ordered product. In particular, rank-two and rank-three products are real skew matrices. Set $p_i^A=-i\partial_{X_i^A}$. For the standard spinor basis $e_\alpha$,

$$
\begin{aligned}
Q_\alpha
&=\sum_{i,A}\theta^A(\gamma^i e_\alpha)p_i^A
  -\sum_{i<j,A}\theta^A(\gamma^{ij}e_\alpha)[X_i,X_j]^A,\\
c_\alpha(X)
&=\sum_{i,A}\theta^A(\gamma^i e_\alpha)X_i^A.
\end{aligned}
\tag{7}
$$

The accepted domain and algebra statements give, on the physical space,

$$
Q_\alpha\Omega=0,
\qquad
q_H[\psi]=\|Q_\alpha\psi\|^2
\quad\text{for every }\psi\in D(q_H),
\tag{8}
$$

with the same closed form domain for every $\alpha$. The zero state is a Spin(9) singlet and is even in fermion parity.

The symbol identity, polarized in the charge label, gives pointwise away from $X=0$

$$
C_\alpha^*=C_\alpha,
\qquad
\{C_\alpha,C_\beta\}=2\delta_{\alpha\beta}I.
\tag{9}
$$

For completeness, the relevant coefficient inner product is

$$
\sum_{A,i,j}X_i^A X_j^A
(\gamma^i e_\alpha)^t\gamma^j e_\beta
=r^2\delta_{\alpha\beta}.
$$

The spatially antisymmetric gamma term cancels against the symmetric matrix $\sum_A X_i^A X_j^A$. Thus every $C_I$ is pointwise unitary. The value assigned to these multipliers at the origin is immaterial in $L^2$.

These multipliers preserve the physical space: the color contractions in (7) intertwine the coordinate and fermion gauge actions. They also obey spinor covariance under the physical Spin(9) action. The assertion is about gauge-equivariant spinor-valued functions, not scalar invariance of their coordinate dependence.

Here is the form-domain justification used throughout. The accepted maximal-domain lemma gives $\Omega\in H^1_{\mathrm{loc}}$ and $Q_\alpha\Omega=0$ distributionally. Local elliptic regularity also gives smoothness. On the compact annular support of $\chi$, every $C_I$ and its first derivative are bounded and smooth, and the polynomial charge potential is bounded. Therefore

$$
\chi C_I\Omega\in H^1_c(B_R;\mathcal F_N).
\tag{10}
$$

Mollification inside a fixed compact subset of the ball approximates this vector in $H^1$, and hence in every charge graph norm there. Gauge averaging the approximants preserves smoothness and compact support in the ball, commutes with the charges, and gives physical approximants. This proves membership in the physical Dirichlet form domain. Zero extension has the same charge image and form value, so the ball and full-space form values agree for these vectors.

The annular cutoff also makes every distributional product rule below an identity between locally square-integrable functions after multiplication by $\chi$. No assertion that an uncut $C_I\Omega$ lies in the global form domain is needed. One may simply require $m>0$ when selecting $\chi$; the local analyticity and unique continuation of the nonzero ground spinor ensure that a nonzero smooth cutoff supported in an open annulus has this property.

On a fixed ball, the matrix potential in the second-order Hamiltonian is bounded. The Dirichlet form has compact embedding into the physical $L^2$ space by the usual compact embedding for $H^1_0(B_R)$. Thus the physical Dirichlet eigenvalues and their min--max characterization used in (4) are well defined.

## Mixed anticommutator

Define the color-summed fermion bilinear, scalar cubic coefficient, and orbital generator by

$$
\begin{aligned}
F_I&=\sum_A(\theta^A)^t\gamma^I\theta^A,\\
\tau_{ijk}&=\langle[X_i,X_j],X_k\rangle,\\
L_{ij}&=X_j\cdot p_i-X_i\cdot p_j,\\
J_{ij}&=L_{ij}+\frac i4F_{ij}.
\end{aligned}
\tag{11}
$$

The last line is the total rotation convention `alg:rotation-generator` in the accepted source, for the skew spatial matrix whose $ij$ entry is one. Color invariance makes $\tau_{ijk}$ fully alternating. With these conventions the exact identity is

$$
\begin{aligned}
M_{\alpha\beta}:=\{Q_\alpha,c_\beta\}
={}&\delta_{\alpha\beta}
\left(X\cdot p-\frac{iD}{2}\right)\\
&+\sum_{i<j}(\gamma^{ij})_{\alpha\beta}
\left(J_{ij}-\frac{9i}{16}F_{ij}\right)\\
&+\sum_{i<j<k}(\gamma^{ijk})_{\alpha\beta}
\left(3\tau_{ijk}+\frac{3i}{16}F_{ijk}\right).
\end{aligned}
\tag{12}
$$

This is an identity on smooth spinors before gauge or rotation restriction. The color-gauge condition is needed for the common charge form (8), rather than for the calculation of (12).

To derive it, the undifferentiated kinetic anticommutator is

$$
\delta_{\alpha\beta}X\cdot p
+\sum_{i<j}(\gamma^{ij})_{\alpha\beta}L_{ij}.
\tag{13}
$$

Its differentiated part is $-iZ_{\alpha\beta}$, where

$$
Z_{\alpha\beta}
=\sum_{i,A}\theta^A(\gamma^i e_\alpha)
                  \theta^A(\gamma^i e_\beta).
$$

Let $\mathcal A_{\rho\sigma}=\sum_A\theta_\rho^A\theta_\sigma^A$. Its symmetric part is $(d/2)I$, and its skew part expands in the rank-two and rank-three gamma basis:

$$
\mathcal A
=\frac d2 I
+\frac1{16}\sum_{|I|=2,3}\gamma^I F_I.
\tag{14}
$$

The matrices in this skew basis have squared Frobenius norm $16$. Since

$$
\sum_i\gamma^i\gamma^I\gamma^i
=(-1)^{|I|}(9-2|I|)\gamma^I,
$$

equation (14) gives

$$
Z
=\frac D2 I
+\frac5{16}\sum_{i<j}\gamma^{ij}F_{ij}
-\frac3{16}\sum_{i<j<k}\gamma^{ijk}F_{ijk}.
\tag{15}
$$

The bracket multiplier contributes a scalar in fermion space:

$$
\sum_{i<j,k}
(\gamma^{ij}\gamma^k)_{\alpha\beta}
\langle[X_i,X_j],X_k\rangle
=3\sum_{i<j<k}(\gamma^{ijk})_{\alpha\beta}\tau_{ijk}.
\tag{16}
$$

Terms with repeated indices vanish, and the three possible choices of the bracket pair in a fixed triple give the factor three. Combining (13)--(16) first gives $L_{ij}-5iF_{ij}/16$ in the rank-two term. Replacing $L_{ij}$ by $J_{ij}-iF_{ij}/4$ proves (12).

In particular, total rotational invariance does not remove the mixed anticommutator on $\Omega$. The rank-two term becomes $-9iF_{ij}\Omega/16$, and the rank-three term remains. The estimate below does not discard either term.

## Bounded second commutator

Normalization of (12) gives

$$
N_{\alpha\beta}:=\{Q_\alpha,C_\beta\}
=\frac{\sqrt2}{r}M_{\alpha\beta}
+\frac{i}{\sqrt2r}C_\alpha C_\beta.
\tag{17}
$$

Indeed, $[Q_\alpha,\sqrt2/r]=i\sqrt2\,c_\alpha/r^3$. On the diagonal, (12) and (17) reduce to the exact scalar differential operator

$$
N_{\alpha\alpha}=-i\sqrt2\,\mathscr T.
\tag{18}
$$

For all charge labels the second commutator is a bounded multiplication operator on each annulus, with the rank-independent estimate

$$
\boxed{
\|[N_{\alpha\beta},C_\gamma](X)\|_{\mathrm{op}}
\leq\frac{43}{r}.
}
\tag{19}
$$

Here is a direct bound with its constants. The scalar cubic multiplier in (12) commutes with every $C_\gamma$. The dilation part also commutes because $C_\gamma$ is homogeneous of degree zero. Gamma covariance and the CAR give

$$
[J_{ij},C_v]=\frac i2C_{\gamma^{ij}v},
\qquad
\|[J_{ij},C_\gamma]\|\leq\frac12,
\qquad
\|[F_I,C_\gamma]\|\leq2
\quad(|I|=2,3).
\tag{20}
$$

For the last bound, $[F_I,\theta^A(z)]=2\theta^A(\gamma^I z)$, and $\gamma^I$ is orthogonal. Acting on all color components preserves the coefficient-vector norm defining $C_\gamma$. The rotation identity in (20) includes the orbital derivative of $C_v$; it follows either by covariance or by cancellation of that derivative against the spin action in $J_{ij}$.

For distinct $\alpha,\beta$, orthogonality and completeness of the skew gamma basis imply

$$
\sum_{|I|=2,3}|(\gamma^I)_{\alpha\beta}|^2=8.
\tag{21}
$$

For example, expand the elementary skew matrix with $\alpha\beta$ entry one in that basis and compare Frobenius norms. There are $36$ rank-two and $84$ rank-three products. Equations (12), (20), and (21), followed by Cauchy--Schwarz, give

$$
\begin{aligned}
\|[M_{\alpha\beta},C_\gamma]\|
&\leq
\frac{13}{8}\sum_{i<j}|(\gamma^{ij})_{\alpha\beta}|
+\frac38\sum_{i<j<k}|(\gamma^{ijk})_{\alpha\beta}|\\
&\leq
\sqrt{8\left(36\frac{169}{64}+84\frac9{64}\right)}
=\sqrt{855}.
\end{aligned}
\tag{22}
$$

Finally, $\|[C_\alpha C_\beta,C_\gamma]\|\leq2$, so (17) yields

$$
\|[N_{\alpha\beta},C_\gamma]\|
\leq\frac{\sqrt{1710}+\sqrt2}{r}<\frac{43}{r}.
$$

For $\alpha=\beta$ the commutator is exactly zero by (18), so the same estimate holds. The cancellation of the cubic contribution is exact. No bound on $\tau_{ijk}\Omega$ or on a fermion bilinear applied to $\Omega$ was used.

## Word energy

Equation (18), the radial cutoff commutator, and $Q_\beta\Omega=0$ give

$$
Q_\beta(\chi C_\beta\Omega)
=-i\sqrt2\left(\chi\mathscr T\Omega+\frac{\chi'}2\Omega\right).
\tag{23}
$$

Thus $q_H[\chi C_\beta\Omega]^{1/2}=s$, independently of $\beta$. The common physical charge form in (8) is essential: it gives the same norm when the charge on the left of (23) is replaced by any $Q_\alpha$, even though its vector-valued image changes. Since

$$
[Q_\alpha,\chi]
=-\frac{i\chi'}{\sqrt2}C_\alpha,
$$

one obtains

$$
\begin{aligned}
\chi N_{\alpha\beta}\Omega
&=Q_\alpha(\chi C_\beta\Omega)
  -[Q_\alpha,\chi]C_\beta\Omega,\\
\|\chi N_{\alpha\beta}\Omega\|
&\leq s+\frac b{\sqrt2}.
\end{aligned}
\tag{24}
$$

This controls the action of the entire mixed anticommutator on the zero state, including its angular and cubic terms, using the single-generator energy.

For a word $W=C_{i_1}\cdots C_{i_\ell}$, move $Q_\alpha$ through the word by $Q_\alpha C_\beta=N_{\alpha\beta}-C_\beta Q_\alpha$. Its final action on $\Omega$ is zero. This gives $\ell$ terms, each with one $N_{\alpha i_k}$ and a suffix of length $\ell-k$. Move that $N$ to the right through its suffix, using ordinary commutators. The resulting terminal term has norm at most $s+b/\sqrt2$ after multiplication by $\chi$, by (24) and unitarity of the other factors. Each commutator term has norm at most $43c$ by (19). There are

$$
\sum_{k=1}^{\ell}(\ell-k)=\frac{\ell(\ell-1)}2
$$

such terms. Lastly,

$$
Q_\alpha(\chi W\Omega)
=\chi Q_\alpha W\Omega+[Q_\alpha,\chi]W\Omega,
$$

and the last term has norm $b/\sqrt2$. This proves (3), including the empty word. Every step takes place on the compact annular support justified in (10); moving an uncut vector through a global operator domain is not part of the proof.

## Gram bound

Put $\phi=\chi\Omega$ and

$$
\mathcal W_\phi
=\operatorname{span}_{\mathbb C}\{C_I\phi:I\subset\{1,\ldots,16\}\}.
\tag{25}
$$

The bounded operators $C_\alpha$ give an exact unital representation of the complex Clifford algebra $\mathrm{Cl}_{16}(\mathbb C)\cong M_{256}(\mathbb C)$ on the physical Hilbert space. Consequently one can write

$$
\mathcal H_{\mathrm{phys}}\cong S_{256}\otimes\mathcal K,
\qquad C_\alpha=\Gamma_\alpha\otimes I.
\tag{26}
$$

This is an abstract decomposition of the bounded multiplication representation; it asserts no Hamiltonian invariance of either tensor factor. Since rotations act on the generator label as the real 16-dimensional Spin(9) spin representation, their unitary action has the form

$$
U(g)=\sigma(g)\otimes\tau(g).
\tag{27}
$$

Here $\sigma$ is the canonical Spin(9) action on the Clifford module obtained from the lift to Spin(16). The quotient of $U(g)$ by this implementing action commutes with the full matrix algebra in (26), which supplies $\tau$.

The primary branching identity is

$$
S_{256}\big|_{\operatorname{Spin}(9)}
\cong\mathbf{44}\oplus\mathbf{84}\oplus\mathbf{128}.
\tag{28}
$$

The two chiral Spin(16) modules restrict as $128=44\oplus84$ and $128'=128$. This is stated in [Ferrara--Marrani--Trigiante, *Super-Ehlers in Any Dimension*, equation (2.6)](https://arxiv.org/html/1206.1255#S2.SS1), with the three Spin(9) summands identified as the symmetric traceless rank-two tensor, three-form, and gamma-traceless vector-spinor representations. The source supplies (28); the density and Gram arguments that follow are finite-dimensional consequences derived here.

Since $\phi$ is rotation invariant, its reduced density $\rho_S=\operatorname{Tr}_{\mathcal K}|\phi\rangle\langle\phi|$ commutes with $\sigma$. The branching is multiplicity free, so Schur's lemma gives

$$
\rho_S=a_{44}I_{44}\oplus a_{84}I_{84}\oplus a_{128}I_{128},
\qquad
\sum_{j\in\{44,84,128\}}j a_j=m,
\qquad a_j\geq0.
\tag{29}
$$

The Schmidt rank $r_\phi=\operatorname{rank}\rho_S$ is therefore at least $44$. Acting by the full matrix algebra on the first Schmidt factor gives

$$
\mathcal W_\phi=S_{256}\otimes\mathcal K_\phi,
\qquad
\dim\mathcal K_\phi=r_\phi,
\qquad
\dim\mathcal W_\phi=256r_\phi\geq11264.
\tag{30}
$$

There is also a quantitative Gram conclusion. Let $\mathcal V:\mathbb C^{65536}\to\mathcal H_{\mathrm{phys}}$ send the standard basis vector indexed by $I$ to $C_I\phi$. Clifford monomials are an orthogonal matrix basis with squared Hilbert--Schmidt norm $256$. Their finite twirl therefore gives

$$
\mathcal V\mathcal V^*
=\sum_I|C_I\phi\rangle\langle C_I\phi|
=256I_{256}\otimes\rho_{\mathcal K},
\qquad
\rho_{\mathcal K}=\operatorname{Tr}_{S_{256}}|\phi\rangle\langle\phi|.
\tag{31}
$$

One can prove the twirl by expanding a matrix in the monomial basis: every nonidentity basis element cancels under conjugation, and the identity coefficient is its trace divided by $256$. Equivalently, $65536^{-1}\sum_I\Gamma_I A\Gamma_I^*=(\operatorname{Tr}A/256)I$.

The nonzero spectra of the two reduced densities coincide, as do those of $\mathcal V\mathcal V^*$ and the Gram matrix $G=\mathcal V^*\mathcal V$. Hence the nonzero Gram eigenvalues are

$$
256a_j\quad\text{with multiplicity }256j,
\qquad j\in\{44,84,128\},\quad a_j>0.
\tag{32}
$$

By (29), at least one $a_j$ is at least $m/256$. Equation (32) proves that $G$ has at least $11264$ eigenvalues at least $m$. The entire Gram matrix may be singular and may have additional small positive eigenvalues. Only its stated well-conditioned block is used.

The existence of 256 independent vectors itself needs no branching result: any nonzero cyclic module for $M_{256}(\mathbb C)$ has dimension divisible by $256$. More explicitly, the eight commuting involutions $iC_{2k-1}C_{2k}$ have 256 mutually orthogonal joint spectral projections summing to the identity. One projection sends $\phi$ to a vector of squared norm at least $m/256$. Applying all products of $C_1,C_3,\ldots,C_{15}$ gives 256 equal-norm orthogonal vectors in the distinct joint sign sectors. The larger conditioned block in (32) is what improves the trace estimate below.

## Min--max step

Let $E$ be the coefficient-space spectral subspace of $G$ for eigenvalues at least $m$, and let $n_E=\dim E\geq11264$. On $E$,

$$
\|\mathcal Vz\|^2\geq m\|z\|^2.
\tag{33}
$$

The positive semidefinite form $z\mapsto q_H[\mathcal Vz]$ is represented by a finite matrix $A_E$. If $z_1,\ldots,z_{n_E}$ is an orthonormal basis of $E$, extension to a full coefficient-space orthonormal basis and positivity give

$$
\operatorname{Tr}A_E
=\sum_{j=1}^{n_E}q_H[\mathcal Vz_j]
\leq\sum_Iq_H[C_I\phi].
\tag{34}
$$

For increasing eigenvalues $\mu_k$ of $A_E$, positivity implies

$$
(n_E-255)\mu_{256}\leq\operatorname{Tr}A_E.
$$

The images under $\mathcal V$ of the first 256 coefficient eigenvectors are independent by (33), belong to the physical ball form domain by (10), and have Rayleigh quotient at most $\mu_{256}/m$ on their span. Dirichlet min--max gives

$$
\boxed{
\lambda_{256}^D(R)
\leq\frac{\sum_Iq_H[C_I\phi]}{11009m}.
}
\tag{35}
$$

There are $\binom{16}{\ell}$ increasing monomials of length $\ell$. Substitution of (3) into (35) proves (4), and bounding each word by its length-16 bound proves (5). Neither this argument nor the Clifford decomposition treats $\mathcal W_\phi$ as a Hamiltonian-invariant subspace.

## Remaining radial estimate

To compare with the natural radius, write

$$
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6},
\qquad R_N=C_0\mathfrak s_N.
\tag{36}
$$

Suppose the selected cutoff is supported where $a_0\mathfrak s_N<r<C_0\mathfrak s_N$, with fixed $0<a_0<C_0$. Then the inverse-radius term is already controlled:

$$
\frac{c^2}{m}\leq\frac1{a_0^2\mathfrak s_N^2}
=O(N^{-5/3})=o(N^{-1}).
\tag{37}
$$

Thus a precise sufficient estimate for the still unproved natural-scale conclusion is

$$
\boxed{
\frac{s^2+b^2}{m}=O(N^{-1})
\quad\Longrightarrow\quad
\lambda_{256}^D(C_0\mathfrak s_N)=O(N^{-1}).
}
\tag{38}
$$

Replacing $O$ by $o$ in the premise gives $2N\lambda_{256}^D(C_0\mathfrak s_N)\to0$. No rank-uniform lower bound on $m$ is required if the ratios themselves are controlled.

The derivative in $s$ is the full radial derivative of the half-density spinor. In polar coordinates put

$$
\Phi(r,\omega)=r^{(D-1)/2}\Omega(r\omega).
$$

Then, with the sphere measure understood,

$$
\begin{aligned}
m&=\int\chi^2\|\Phi\|^2\,dr\,d\omega,\\
s^2&=2\int\left\|\chi\partial_r\Phi+\frac{\chi'}2\Phi\right\|^2\,dr\,d\omega,\\
b^2&=\int(\chi')^2\|\Phi\|^2\,dr\,d\omega.
\end{aligned}
\tag{39}
$$

In particular, a bound only on the scalar radial probability density does not automatically bound $s$. Where $p(r)=\|\Phi(r,\cdot)\|^2$ is positive, writing $\Phi=\sqrt p\,u$ with $\|u\|=1$ gives

$$
\|\partial_r\Phi\|^2
=\frac{|p'|^2}{4p}+p\|\partial_r u\|^2.
\tag{40}
$$

The second term records radial variation of the angular and fermionic profile and cannot be dropped in an upper bound. For a version without the cutoff cross term, put $A=\|\chi\mathscr T\Omega\|$. The elementary inequalities

$$
s^2\leq4A^2+b^2,
\qquad
A^2\leq s^2+\frac12b^2
\tag{41}
$$

show that control of $(A^2+b^2)/m$ and of $(s^2+b^2)/m$ is equivalent up to fixed constants.

The cutoff cost is also a ratio of actual truncated probabilities. If $|\chi'|\leq L/\mathfrak s_N$ and its derivative is supported in a transition set with ground-state probability $t_N$, then

$$
\frac{b^2}{m}\leq\frac{L^2}{\mathfrak s_N^2}\frac{t_N}{m}.
\tag{42}
$$

Thus $t_N/m=O(N^{2/3})$ suffices for the $O(N^{-1})$ cutoff contribution, with the corresponding little-$o$ statement. This observation does not prove that ratio or the separate radial spinor estimate.

The present argument therefore removes the anisotropy denominator appearing in [the polynomial trial construction](core-trial.md) and handles the mixed cubic term without an extra moment assumption. Its remaining input is the explicit truncated radial control in (38), or equivalently (41) together with the cutoff ratio. No such rank-dependent estimate is proved here. These trial inequalities supply neither a positive global spectral atom nor a resolution of Physics Atlas #70.

The fourteenth batch derives an [exact radial spinor energy identity](radial-spinor-energy.md), replacing the derivative quantity by a signed truncated Yukawa expectation and an explicit scalar cutoff cost. Its direct bound reaches only $N^{1/3}$ at the natural radius; the needed $N^{-1}$ cancellation remains unproved. The [transported Clifford trial](radial-trial-transport.md) supplies an orthonormal moving-frame formulation, but proves that a low full-orbit trace already implies this original radial criterion after scalar reweighting. Selecting a smaller subspace remains a distinct possibility.
