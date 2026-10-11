# Selected-state obstruction to a fixed spectator factor

## Result

There is no nonzero exact BFSS eigenvector that is a product of an arbitrary collective wavefunction and an arbitrary fixed transverse wavefunction across the Cartesian splitting associated with a proper nonzero Lie subalgebra of $\mathfrak{su}(N)$. The transverse factor may be non-Gaussian and may include arbitrary transverse fermions. The proof needs neither finite transverse moments nor an intertwining identity on a whole source sector.

This is a new obstruction to a selected-state construction. It does not exclude a coordinate-dependent transverse state, source–transverse entanglement, a gauge average of a product, or positive point spectrum in general. In particular it does not settle the existence question in [the task](../input/70-bfss-finite-mass-point-spectrum.md).

Status: complete derivation below; no independent review was commissioned. The operator and physical domain are the canonical ones in the task. The only analytic result used beyond local elliptic regularity is unique continuation for finite systems with a common scalar principal operator.

## Exact splitting

Use the real vector space of traceless Hermitian matrices with inner product $\langle A,B\rangle=\operatorname{Tr}(AB)$ and Lie bracket $\llbracket A,B\rrbracket=-i[A,B]$. Let

$$
0\ne\mathfrak g\subsetneq\mathfrak{su}(N),
\qquad \mathfrak m=\mathfrak g^\perp.
$$

Ad-invariance of the trace form gives

$$
\llbracket\mathfrak g,\mathfrak g\rrbracket\subset\mathfrak g,
\qquad
\llbracket\mathfrak g,\mathfrak m\rrbracket\subset\mathfrak m.
$$

Write $X_I=q_I+z_I$, with $q_I\in\mathfrak g$ and $z_I\in\mathfrak m$. Both real Clifford summands have even dimension, $16\dim\mathfrak g$ and $16\dim\mathfrak m$, so the ambient Hilbert space has the exact graded tensor factorization

$$
\mathcal H_N^{\mathrm{amb}}
\cong
L^2(\mathfrak g^9;F_{\mathfrak g})
\widehat\otimes
L^2(\mathfrak m^9;F_{\mathfrak m}).
$$

The statement concerns a physical eigenvector which, in this ambient Cartesian factorization, happens to have the form

$$
\Psi(q,z)=\phi(q)\otimes\chi(z),
\qquad
0\ne\phi\in L^2(\mathfrak g^9;F_{\mathfrak g}),
\quad
0\ne\chi\in L^2(\mathfrak m^9;F_{\mathfrak m}).
\tag{1}
$$

Neither factor is assumed to be an eigenvector of a separately quantized Hamiltonian. No gauge invariance of either factor separately is assumed.

**Proposition.** For every proper nonzero $\mathfrak g\subset\mathfrak{su}(N)$, no vector of the form (1) can satisfy $h_N\Psi=E\Psi$ in the canonical physical domain, for any real $E$.

## Highest mixed degree

The canonical bosonic potential is

$$
V(X)=\frac12\sum_{I<J}
\|\llbracket X_I,X_J\rrbracket\|^2.
$$

For each pair define

$$
A_{IJ}=\llbracket q_I,q_J\rrbracket,
\quad
B_{IJ}=\llbracket q_I,z_J\rrbracket
+\llbracket z_I,q_J\rrbracket,
\quad
C_{IJ}=\llbracket z_I,z_J\rrbracket.
$$

Since $A_{IJ}\in\mathfrak g$ and $B_{IJ}\in\mathfrak m$, the term of degree three in $q$ and one in $z$ vanishes exactly. The expansion is

$$
V(q+z)=V(q)+V(z)+M_q(z)+L_q(z),
\tag{2}
$$

where

$$
M_q(z)=\frac12\sum_{I<J}\|B_{IJ}\|^2
+\sum_{I<J}\langle A_{IJ},C_{IJ}\rangle,
\tag{3}
$$

$$
L_q(z)=\sum_{I<J}\langle B_{IJ},C_{IJ}\rangle.
$$

Here $M_q(z)$ is scalar, real, quadratic in $q$, and quadratic in $z$; $L_q(z)$ is linear in $q$ and cubic in $z$. The Yukawa operator is a finite matrix linear in $q$ and $z$. The Cartesian kinetic energy is the sum of the two Laplacians, with no mixed derivative.

Consequently, once the normal factor $\chi$ has been projected out, the unique term of degree two or higher in $q$ is the scalar multiplier $M_q(z)$. This observation is independent of the spectrum of the collective operator.

## Local projection

A physical eigenvector satisfies the full ambient differential equation in the distributional sense. Indeed, the differential expression commutes with the compact gauge action; averaging an arbitrary compactly supported test spinor over the gauge group gives a physical test spinor, and pairing either test with a gauge-invariant eigenvector gives the same equation. Thus local elliptic regularity makes $\Psi$ smooth.

The product factors in (1) admit smooth representatives as well. For example, contracting the smooth $\Psi$ against a compactly supported smooth transverse test with nonzero pairing with $\chi$ recovers a nonzero constant times $\phi$. A corresponding collective contraction recovers $\chi$.

Let $\zeta\in C_c^\infty(\mathfrak m^9;F_{\mathfrak m})$ satisfy

$$
\langle\zeta,\chi\rangle=0.
\tag{4}
$$

Test the exact eigen-equation in the normal variable against $\zeta$. The collective kinetic energy, $V(q)$, the eigenvalue term, and every operator acting only on the collective factor vanish because of (4). Equations (2)–(3), the linear Yukawa term, and the normal kinetic energy leave the pointwise finite-dimensional equation

$$
\langle\zeta,M_q\chi\rangle\,\phi(q)
+R_\zeta(q)\phi(q)=0,
\tag{5}
$$

where $R_\zeta(q)$ is a matrix on $F_{\mathfrak g}$, polynomial of degree at most one in $q$. In particular,

$$
\|R_\zeta(q)\|\le C_\zeta(1+|q|).
\tag{6}
$$

All coefficients in (5) exist without any global moment assumption on $\chi$: multiplication is paired against a compactly supported test, and normal derivatives may be moved onto that test. No projection involving the possibly undefined vector $M_q\chi\in L^2$ is used.

## Escape in the collective variable

The nonzero set of $\phi$ is unbounded. Otherwise $\phi$ would have compact support and $\Psi$ would vanish on a nonempty open cylinder in the full Cartesian space. A smooth finite-component solution of

$$
\Delta\Psi=W(X)\Psi
$$

with locally bounded matrix $W$ has unique continuation. The BFSS eigen-equation is of this form, with polynomial matrix coefficients. The extension to a finite system with a common principal operator is stated explicitly in Remark 3, original page 248, of [Aronszajn, “A unique continuation theorem for solutions of elliptic partial differential equations or inequalities of second order” (1957)](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf). It rules out such an open zero set for a nonzero eigenvector.

Choose $q_n$ with $\phi(q_n)\ne0$ and $t_n=|q_n|\to\infty$. After passing to a subsequence,

$$
u_n=q_n/t_n\longrightarrow u,
\qquad |u|=1.
$$

Divide the norm estimate from (5) by $t_n^2\|\phi(q_n)\|$. Homogeneity of $M$ and (6) give, for every test satisfying (4),

$$
|\langle\zeta,M_{u_n}\chi\rangle|
\le \frac{C_\zeta(1+t_n)}{t_n^2}
\longrightarrow0.
$$

Continuity of the coefficients of $M_u$ therefore yields

$$
\langle\zeta,M_u\chi\rangle=0
\quad\text{whenever}\quad
\langle\zeta,\chi\rangle=0.
\tag{7}
$$

The same subsequence works for all tests: only $u_n\to u$ was used, and $\zeta$ was arbitrary. The distributional functional in (7) must be a scalar multiple of pairing with $\chi$. To see this, fix one compact test with nonzero pairing with $\chi$ and subtract a suitable multiple of it from any other test. Thus, for some constant $\lambda$,

$$
(M_u(z)-\lambda)\chi(z)=0
\quad\text{as a distribution, hence almost everywhere.}
\tag{8}
$$

## Nonconstant multiplier

The action of $\mathfrak g$ on $\mathfrak m$ is faithful. Indeed, its kernel

$$
\mathfrak i=\{a\in\mathfrak g:
\llbracket a,\mathfrak m\rrbracket=0\}
$$

is an ideal of $\mathfrak g$ by Jacobi and $\mathfrak g$-invariance of $\mathfrak m$. Since $\mathfrak m$ commutes with $\mathfrak i$, it is also an ideal of $\mathfrak{su}(N)$. Simplicity and $\mathfrak i\subset\mathfrak g\subsetneq\mathfrak{su}(N)$ force $\mathfrak i=0$.

For the nonzero tuple $u$, choose $I$ with $u_I\ne0$. Faithfulness gives a $Y\in\mathfrak m$ with $\llbracket u_I,Y\rrbracket\ne0$. Choose any $J\ne I$ and let $z_J=Y$, with all other $z_K=0$. Every $C_{KL}$ then vanishes, whereas the $(I,J)$ summand of the squared term in (3) is strictly positive. Hence

$$
M_u(z)>0,
\qquad M_u(0)=0.
$$

So $M_u$ is a nonconstant real quadratic polynomial for every nonzero $u$. A level set of a nonconstant real polynomial has Lebesgue measure zero. Equation (8) would support every component of the $L^2$ spinor $\chi$ on such a level set, forcing $\chi=0$. If $\lambda$ is nonreal, the zero set in (8) is empty and the same conclusion holds. This contradicts (1) and proves the proposition.

## Consequence for a rank lift

For any proper representation embedding $\rho:\mathfrak{su}(k)\hookrightarrow\mathfrak{su}(N)$, no selected exact source eigenstate can be promoted to a full exact target eigenstate by tensoring its rescaled collective profile with one fixed normal state. This remains true if that normal state is interacting, non-Gaussian, fermion-valued, or chosen separately for each rank and each selected source state. It also excludes an exact product lift of a source threshold state.

For a fixed spectator factor, this result removes the Gaussian assumption. It complements the obstruction to a specific varying-width real-Gaussian ansatz in [the transverse-coupling note](transverse-coupling.md); that coordinate-dependent ansatz has a different scope. The present proof does not require that the lift intertwine an entire source rotation sector or any collection of source eigenstates.

The exact Cartesian-product assumption is essential to the proof. Gauge averaging generally makes a product entangled across this splitting, and a normal profile $\chi(q,z)$ produces additional collective derivatives. Both leave the scope of (5). A viable rank lift must therefore provide actual collective–normal dependence or a different nonlocal mechanism, together with the exact target eigen-equation; the formal index scaling in [the dressed-collective note](dressed-collective.md) alone does not provide it.
