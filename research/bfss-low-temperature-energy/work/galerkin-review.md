# Galerkin review

This independent audit covers the finite-compression theorem and planar-consequence section of [planar-variational-route.md](planar-variational-route.md). The repository instruction, [entry](../ENTRY.md), and [complete problem](../input/problem.md) were read. The theorem passes: at each fixed positive mass, the actual full-singlet pressure has an oscillator Galerkin approximation with error $O_{m,I}((1+\log K)/K)$, uniformly in rank and on compact positive inverse-temperature intervals. No mathematical correction was found. A separate delegated audit independently checked the entropy and envelope arguments. The later Euclidean representation and literature discussion are outside this review's scope.

## Cutoff and moment

The total bosonic occupation $Q_N$ commutes with the complete gauge action. Its cutoff therefore preserves the full singlet space, including states with coupled bosonic and fermionic color representations. No fermion occupation cutoff or gauge-entropy approximation is imposed.

The lower form estimate

\[
H_{N,m}\ge c_m(Q_N+D/2)-32d/m^2,
\qquad c_m=\min\{1,m^2/2\},\quad D=9d,
\]

together with the previously proved finite-mass energy bound gives $\operatorname{Tr}\rho Q_N\le A_{m,I}N^2$. The energy bound is uniform on a compact interval $I\subset(0,\infty)$ because pressure secants only require estimates on a larger compact positive interval, for example at $\beta$ and $\beta/2$. There is no use of an unjustified higher-moment consequence of the form inequality.

Finite Hermite sums lie in the Hamiltonian operator domain. Gaussian decay controls the polynomial potential and its kinetic derivatives; invariant radial cutoffs give graph-norm approximation by the specified core. Thus the finite compression is well defined.

## Localization and rank dependence

Every Hamiltonian term changes total occupation by at most four. The compressed operator-norm estimate has the necessary rank dependence:

\[
\|P_LH_{N,m}P_L\|
\le C_m\left[L+N^2+\frac{(L+N^2)^2}{N}\right].
\tag{1}
\]

The quadratic and fermionic terms contribute $O_m(L+N^2)$. In particular, the pointwise fermion bound gives a quadratic-form estimate $C\sqrt{d(L+D)}$, which is at most $C(L+N^2)$.

For the quartic term, $0\le V\le Nr^4$ follows even from the elementary Hilbert--Schmidt commutator bound. The stated integration by parts is correctly normalized:

\[
2\operatorname{Re}\langle T\psi,(Nr^2/2)\psi\rangle
=\frac12\int r^2|\nabla\psi|^2-\frac D2\|\psi\|^2.
\]

It gives $\|r^2P_L\|\le(2/N)\sqrt{(L+D/2)^2+D/2}$ and therefore the last term of (1). Replacing this calculation by a degree-only estimate would not justify the claimed rank-uniform result.

For $W=KN^2$, the exact localization remainder has blocks

\[
\Pi_nR\Pi_\ell
=-\frac12[(f_n-f_\ell)^2+(g_n-g_\ell)^2]
\Pi_nH\Pi_\ell.
\tag{2}
\]

The squared differences are $O(W^{-2})$, because $|n-\ell|\le4$. Only nine occupation diagonals occur. For each fixed diagonal the input sectors and output sectors are separately orthogonal, so its norm is bounded by the largest block norm; the number of states inside each sector introduces no additional factor. All nonzero blocks lie in $[W-4,2W+4]$. Combining (1)--(2) gives

\[
\|R\|\le C_m/N,
\qquad
|\operatorname{Tr}\rho R|\le C_{m,I}/(KN).
\tag{3}
\]

The second estimate uses the first oscillator moment and the fact that the enlarged shell has $Q_N\ge W/2$ for $K\ge2$, $N\ge2$. It does not require $\rho$ to commute with $Q_N$: $R=SRS$ for the shell projection, and $|\operatorname{Tr}\rho R|\le\|R\|\operatorname{Tr}\rho S$.

There is no unbounded commutator left uncontrolled. Both $f$ and $g-1$ have finite Hermite range, which is contained in the Hamiltonian domain. They preserve its form domain, and (2) extends to a bounded finite-rank remainder. The energy identity can be summed in a Hamiltonian eigenbasis against the Gibbs weights; positivity on singlets and the finite Gibbs energy justify the branch energy traces.

## Entropy and discarded branch

The tail probability obeys $r=\operatorname{Tr}\rho g^2\le A_{m,I}/K$. At sufficiently large $K$, $r\le1/2$ and the normalized retained branch $\sigma=f\rho f/(1-r)$ is well defined. When $r>0$, the discarded branch $\tau=g\rho g/r$ satisfies $\operatorname{Tr}\tau Q_N\le A_{m,I}N^2/r$.

Comparison with the unrestricted oscillator Gibbs state at inverse parameter $r$ proves

\[
S(\tau)\le N^2[B_{m,I}+9\log(1/r)].
\tag{4}
\]

This proves finite tail entropy independently of the flag inequality. The original Gibbs entropy is finite, and the retained branch has finite rank. Hence dephasing the two-dimensional flag legitimately gives

\[
S(\rho)\le h_2(r)+(1-r)S(\sigma)+rS(\tau)
\]

without an undefined subtraction of infinite entropies. Enlarging the oscillator comparison trace in (4) changes neither branch's singlet support.

Both branches remain singlets, where $H_{N,m}\ge0$. Thus the tail energy may be dropped. With $\varepsilon=|\operatorname{Tr}\rho R|$, the precise variational chain is

\[
\log Z\le(1-r)[S(\sigma)-\beta\operatorname{Tr}\sigma H]
+h_2(r)+rS(\tau)+\beta\varepsilon
\le(1-r)\log Z^{(2K)}+h_2(r)+rS(\tau)+\beta\varepsilon.
\tag{5}
\]

The bounded factor $\beta$ is absorbed in $C_{m,I}$ in the source note. Keeping the factor $1-r$ is essential. The common oscillator and invariant fermion vacuum gives

\[
\log Z^{(2K)}\ge-\beta d[9(1+m^2)/4+9].
\]

Subtracting $\log Z^{(2K)}$ from (5) therefore costs at most another $O_{m,I}(rN^2)$, even when pressure is negative. There is no normalization or sign loss from discarding the tail. Equations (3)--(4), $h_2(r)=O(r[1+\log(1/r)])$, and $r\le A/K$ prove the stated $O_{m,I}((1+\log K)/K)$ normalized error after relabeling $2K$ as $K$.

## Planar implication and limit scope

The dimension bound $2^{8d}\binom{\lfloor KN^2\rfloor+9d}{9d}$ and its stated normalized logarithmic limit are correct. They only bound the ambient finite dimension; they do not replace interacting singlet matrix elements by oscillator energies.

Nested Galerkin spaces increase the compressed heat traces by min-max. If $\epsilon_K\to0$ is the proved error, then

\[
p_K^\pm\le p^\pm\le p_K^\pm+\epsilon_K,
\]

where the signs denote the corresponding rank limsup or liminf. This proves both monotone envelope identities in the source note. A unique rank limit for every fixed $K$, or the weaker condition $p_K^+-p_K^-\to0$, would consequently prove the continuum pressure limit.

Neither condition is proved by the Galerkin theorem. Finite-dimensionality at each rank does not establish a planar limit. Uniform approximation on compact temperature intervals also does not by itself prove differentiability of a limiting pressure, so energy convergence at every temperature remains a separate issue. All constants may deteriorate as $m\downarrow0$; the argument supplies no rank--mass limit exchange or thermal mass-removal result.
