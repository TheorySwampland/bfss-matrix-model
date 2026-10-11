# Adiabatic zero-point correction

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. Scope: an exactly solvable frozen fast calculation near an isotropic SU(2)+1 configuration, and the obstruction to treating it as the complete quantum channel energy. The deductions below are new and have not been independently reviewed.

## Result

The phrase “the supersymmetric fast zero-point energy cancels” needs a specified operator. At a noncommuting internal SU(2) configuration, the existing [common-kernel theorem](common-fast-kernel.md) already excludes a simultaneous vacuum of all sixteen frozen fast charges. The present calculation distinguishes two further quantities explicitly:

* A static background-field determinant for the isotropic block begins with the attractive term $-75a^8/(128r^7)$.
* Freezing the bosonic Hamiltonian after solving the linearized Gauss constraint, while retaining its exact fast kinetic metric, gives a different oscillator trace. Its first term is positive, $3a^4/(2r^3)$.

Both formulas below are exact for their stated finite quadratic models. Neither is the complete adiabatic energy of an excited BFSS cluster. The second model still omits the slow momentum, the fermionic Gauss term, density corrections, slow differentiation of the fast eigenvector, and virtual fast excitations. The first model is a background-field quantity evaluated at a static configuration which does not solve the classical equations of motion. Their difference makes a concrete obstruction: diagonal frozen oscillator energies do not determine even the first power or sign of the physical channel correction.

For the associated rotating classical solution, the already available classical one-loop invariant gives the explicit coefficient $-675a^8/(128r^7)$. This is nine times the static coefficient. It remains a bosonic classical one-loop symbol; it is not a certified coefficient of a quantum effective Hamiltonian on an exact SU(2) eigenstate.

## Background

Use ordinary matrix commutators in this note and put

$$
B_i=\frac a2\sigma_i\quad(i=1,2,3),\qquad B_i=0\quad(i=4,\ldots,8),
$$

inside the $2\times2$ block. Choose the center separation in direction 9,

$$
b_9=\operatorname{diag}(r/3,r/3,-2r/3),
\qquad r>0.
$$

The center difference is therefore exactly $r$. Write the upper-right off-block coordinate as $q_i\in\mathbb C^2$ and impose $q_9=0$. There are sixteen complex physical fast bosonic coordinates. The trace metric gives a complex oscillator $p^\dagger p+\omega^2q^\dagger q$ ground energy $\omega$ for each complex coordinate. In particular all the fast bosonic frequencies equal $r$ when $a=0$.

Set

$$
m^2=r^2+\frac{3a^2}{4},\qquad
(L_k)_{ij}=-i\varepsilon_{kij}\quad(i,j\in\{1,2,3\}).
$$

On $\mathbb C^3\otimes\mathbb C^2$, the operator $L\cdot\sigma$ has eigenvalue $1$ with complex multiplicity four and eigenvalue $-2$ with multiplicity two. This is the decomposition $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$.

## Static determinant

The spatial background-gauge bosonic mass matrix is

$$
(M_{\rm bg}^2)_{ij}=m^2\delta_{ij}+2[B_i,B_j].
$$

Its active three-direction block is $m^2-a^2L\cdot\sigma$. Consequently its squared frequencies are

$$
r^2-\frac{a^2}{4}\quad(4),\qquad
r^2+\frac{11a^2}{4}\quad(2).
$$

There are six further scalar spatial directions, each with color multiplicity two and squared frequency $m^2$. The temporal gauge field and complex ghosts together remove two scalar complex oscillator contributions. The resulting scalar multiplicity is ten. This is the standard background-field counting, not a claim that the spatial Hessian alone is the physical Hamiltonian Hessian.

The fast fermionic one-particle matrix is

$$
D=r\Gamma^9+\frac a2\sum_{i=1}^3\Gamma^i\sigma_i.
$$

Since $\Gamma^9$ anticommutes with the other three gamma matrices,

$$
D^2=r^2+\frac{a^2}{4}\left(\sum_{i=1}^3\Gamma^i\sigma_i\right)^2.
$$

The last square has eigenvalues $1$ and $9$, with multiplicities 24 and 8. One can obtain them by restricting the three gamma matrices to their two-dimensional Pauli representations: the square is $3-2\tau\cdot\sigma$, and $\tau\cdot\sigma$ has triplet/singlet eigenvalues $1,-3$. The positive and negative eigenvalues of $D$ occur in equal numbers. Filling its sixteen negative eigenvalues gives fermionic ground energy

$$
-12\sqrt{r^2+a^2/4}-4\sqrt{r^2+9a^2/4}.
$$

Thus, for $r>a/2$, the static trace is the explicit real expression

$$
\begin{aligned}
\mathcal E_{\rm bg}(r,a)={}&
4\sqrt{r^2-a^2/4}+2\sqrt{r^2+11a^2/4}
+10\sqrt{r^2+3a^2/4}\\
&-12\sqrt{r^2+a^2/4}-4\sqrt{r^2+9a^2/4}.
\end{aligned}
\tag{1}
$$

If $c=(-1/4,11/4,3/4,1/4,9/4)$ and $w=(4,2,10,-12,-4)$, direct rational arithmetic gives

$$
\sum_\alpha w_\alpha c_\alpha^n=0\quad(0\le n\le3),
\qquad
\sum_\alpha w_\alpha c_\alpha^4=15.
$$

Expanding $\sqrt{1+z}$ therefore yields

$$
\boxed{
\mathcal E_{\rm bg}(r,a)
=-\frac{75a^8}{128r^7}
+\frac{2415a^{10}}{1024r^9}
+O(a^{12}r^{-11}).
}
\tag{2}
$$

This is a direct finite-matrix realization of the fourth-order cancellation behind the classical one-loop expression in [Kabat and Taylor, §3](https://arxiv.org/html/hep-th/9711078). It does not prove exact cancellation at nonzero $a$; the displayed first nonzero term is strictly negative.

## Hamiltonian Gauss metric

Now use the actual slice $q_9=0$ and freeze the slow bosonic momentum to zero. At quadratic order, the bosonic Gauss constraint gives

$$
p_9=-\frac1r\sum_{i=1}^8B_ip_i.
$$

This is the classical bosonic principal part of the exact longitudinal substitution in the supplied [slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), equation `fast:gauge-momentum`. Its contribution to the fast kinetic energy is essential. Define the positive Hermitian kinetic matrix

$$
G_{ij}=\delta_{ij}+\frac{B_iB_j}{r^2}.
\tag{3}
$$

Direct expansion of the quartic potential gives the physical-slice quadratic potential matrix

$$
K_{ij}=m^2\delta_{ij}-B_iB_j+2[B_i,B_j].
\tag{4}
$$

For example, for each pair $i<j$ the off-block quadratic part is

$$
|B_iq_j-B_jq_i|^2
+q_i^\dagger[B_i,B_j]q_j-q_j^\dagger[B_i,B_j]q_i,
$$

which proves (4), including its curvature coefficient. The frozen bosonic Hamiltonian is $p^\dagger Gp+q^\dagger Kq$ and its squared oscillator frequencies are the eigenvalues of $G^{1/2}KG^{1/2}$.

In the active three-direction block,

$$
G=1+\frac{a^2}{4r^2}(1-L\cdot\sigma),
\qquad
K=r^2+\frac{a^2}{2}-\frac{3a^2}{4}L\cdot\sigma.
$$

They commute. Their frequency squares are therefore

$$
r^2-\frac{a^2}{4}\quad(4),\qquad
\left(r^2+2a^2\right)\left(1+\frac{3a^2}{4r^2}\right)\quad(2),
$$

and $m^2$ with multiplicity ten in the other five directions. Retaining the same fast-fermion matrix $D$ gives the specified Gauss-principal quadratic trace

$$
\boxed{
\mathcal E_{\rm G}
=\mathcal E_{\rm bg}
+2\left[
\sqrt{r^2+11a^2/4+3a^4/(2r^2)}
-\sqrt{r^2+11a^2/4}
\right].
}
\tag{5}
$$

In particular,

$$
\boxed{
\mathcal E_{\rm G}(r,a)
=\frac{3a^4}{2r^3}
-\frac{33a^6}{16r^5}
+\frac{795a^8}{256r^7}
+O(a^{10}r^{-9}).
}
\tag{6}
$$

The powers through $r^{-5}$ that cancel in (2) do not cancel in (6). The difference is positive for every $r>a/2$ and $a\ne0$.

Equation (6) is not a full-Hamiltonian lower bound. In particular, setting the slow fermionic Gauss contribution to zero is not a legitimate condition on the full Clifford module. The omitted terms must be restored before using this trace in a spectral argument. Equations (3)–(6) instead give an exact obstruction to identifying the commonly used static determinant with the diagonal fast oscillator energy in the Hamiltonian slice.

## Rotating configuration

The static $B_i$ above is not a classical solution. Its internal force obeys

$$
\sum_j[B_j,[B_j,B_i]]=2a^2B_i.
$$

An isotropic three-plane solution is

$$
X_{2k-1}=\frac a2\sigma_k\cos(\Omega t),\qquad
X_{2k}=\frac a2\sigma_k\sin(\Omega t),\qquad
\Omega^2=2a^2.
$$

At $t=0$, its momenta in the three even directions are $P_{2k}=a\Omega\sigma_k/2$. Its energy and three equal angular momenta are

$$
H_b=\frac{9a^4}{4},\qquad
J_k=\frac{a^2\Omega}{2}=\frac{a^3}{\sqrt2}.
$$

The [finite-SU(2) classical invariant](excited-cluster-binding.md#classical-su2-sign) gives

$$
W=60\int_{S^2}\left[(|e|^2-b^2)^2+4b^2|e_\perp|^2\right]d\omega.
$$

For this solution $b^2=a^4/2$, $|e|^2=a^4$, and the electric vector is perpendicular to the magnetic two-plane for every color direction. Hence

$$
W=135a^8,
\qquad
\boxed{
V_{\rm classical\;1\,loop}(r)
=-\frac{675a^8}{128r^7}
=-\frac{25}{24}\frac{H_b^2}{r^7}.
}
\tag{7}
$$

For the static configuration the same formula gives $W=15a^8$, consistent with (2). The ninefold difference in (7) demonstrates why the slow momentum at the rotating minimum cannot be omitted even when the instantaneous internal coordinates agree. The finite-rank and classical restrictions of this interaction are discussed in [Taylor and Van Raamsdonk](https://arxiv.org/html/hep-th/9712159v2); (7) does not identify the coefficient with an exact quantum expectation.

## Adiabatic term

Even an exact normalized fast eigenvector $\chi(y)$ does not remove the slow kinetic energy. For a flat slow term $-\sum_A(2m_A)^{-1}\partial_A^2$, its rank-one diagonal compression is

$$
\sum_A\frac1{2m_A}(-i\partial_A-\mathcal A_A)^2+\Phi,
$$

where

$$
\mathcal A_A=i\langle\chi,\partial_A\chi\rangle,
\qquad
\Phi=\sum_A\frac1{2m_A}
\|(1-P)\partial_A\chi\|^2\ge0.
\tag{8}
$$

For two scalar blocks of sizes 2 and 1 at fixed separation direction, the fast bosonic Gaussian has 32 real coordinates. Its radial derivative obeys

$$
\|\partial_r\chi_r\|^2=\frac4{r^2}.
$$

With $\mu=2/3$, the radial part of (8) alone is $3/r^2$. This is the already recorded exact Gaussian metric; it is not the full effective inverse-square potential. The supplied scalar-block charge compression cancels orbit-spin and density contributions at charge level. Squaring a compressed charge is also different from compressing the squared charge:

$$
PQ^2P=(PQP)^2+PQ(1-P)QP.
$$

Thus even a cancellation in $PQP$ leaves the positive off-subspace term visible in $PQ^2P$. Eliminating that subspace produces the energy-dependent Feshbach term

$$
-PH(1-P)\left[(1-P)(H-E)(1-P)\right]^{-1}(1-P)HP,
\tag{9}
$$

when its inverse exists. This term is negative only when the complementary operator is positive. An excited internal channel does not provide that positivity automatically. Neither (8) nor (9) can be replaced by the assertion that supersymmetry cancels a frozen zero-point sum.

## Uniform gap obstruction

There is a useful quantitative limitation on a simple approach to (9). Suppose the only complementary estimate available is a fast-gap lower bound

$$
(1-P)H(1-P)\ge cr-C_0,
$$

and the selected internal energy is $E_j\to\infty$. To make the resolvent in (9) positive and uniformly bounded using this estimate alone, one must take $r$ of order $E_j$ or larger. If the favorable interaction obeys $C_j\le C E_j^2$ and the exterior begins at $R_j\ge c'E_j$, then its dimensionless radial strength satisfies

$$
\frac{2\mu C_j}{R_j^5}=O(E_j^{-3})\longrightarrow0.
\tag{10}
$$

The exact [nine-dimensional exterior criterion](excited-cluster-binding.md#exterior-binding-criterion) then excludes negative tail levels even at orbital degree zero. Therefore a proof based only on the absolute fast gap and nonnegativity of the internal Hamiltonian cannot both justify a positive complementary inverse and retain this proposed long-range binding mechanism.

This is a limitation of that estimate, not a theorem that adiabatic reduction fails. A sharper argument can use the cancellation of the selected internal energy, detailed transition matrix elements, a near-energy internal spectral decomposition, or a genuinely operator-valued effective construction. At the semiclassical scales $E\asymp a^4$ and $r=\lambda a$, the ordinary time-scale parameter $\Omega/r\asymp\lambda^{-1}$ can be small while $r/E\asymp\lambda/a^3$ is also small. These two notions of separation cannot be substituted for each other.

## Consequence

The noncommuting rotating cluster has no exact common frozen supersymmetric vacuum, and its static determinant is not identically zero. The explicit formulas above supply a tractable test case for any future Hamiltonian adiabatic expansion: it must explain the Gauss-principal terms (6), the slow-momentum dependence (7), the Born–Huang contribution (8), and the complementary correction (9) within one consistent construction.

No sign or leading power has been proved here for the complete quantum channel correction. The missing step is an effective operator with a remainder uniform in the excited internal state and separation scale, including the exact gauge and fermionic terms. Without it, neither a positive frozen trace nor the attractive classical one-loop coefficient proves or excludes a new BFSS eigenvalue.

The weighted rational moments and both square-root expansions were evaluated exactly with SymPy through `uv run --with sympy python`; no floating-point spectral calculation is used in (1)–(7).
