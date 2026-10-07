# Full adjoint charge heat comparison

At fixed positive scalar mass, the unrestricted physical adjoint-multiplicity heat trace and the original full-singlet heat trace have the same normalized free entropy up to a vanishing error. The comparison has no inertia or radius boundary. Its upper bound combines a growing-index spectral Hardy inequality, the adaptive word isometry, and localization of the actual adjoint Gibbs state. A simple radial vector isometry supplies the reverse bound.

The original [entry](../ENTRY.md) and [problem](../input/problem.md) fix the Hamiltonian, all fermions, physical multiplicity convention, scalar regulator, and absence of an additive subtraction. This proof uses the [soft-minimum Hardy theorem](soft-minimum-inertia-hardy27.md), [gap-independent word frame](gap-independent-word-frame27.md), [adaptive assembly](adaptive-inertia-charge-heat27.md), and [actual adjoint Gibbs localization](adjoint-gibbs-spectral-localization27.md). The root derived the uniform assembly and reverse comparison below and read those complete inputs and their reviews. The existing geometric collaborator and its same focused reviewer independently read every paragraph and all eighteen displays of this completed source, as well as the new input proofs and their full reviews; the [sole consolidated full-source review](full-adjoint-charge-heat-review27.md) accepts the argument. A separate existing collaborator also independently checked the reverse-map mechanism. This records shared development followed by full derivation audits, not blind discovery.

## Statement

Put \(d=N^2-1\), and let \(H_{N,m}\) have exactly the componentwise coefficients in the problem. Write

\[
\begin{aligned}
\mathcal H_s&=[L^2(\mathbb R^{9d})\otimes\mathcal F_N]^{SU(N)},\\
\mathcal H_a&=[L^2(\mathbb R^{9d})\otimes\mathcal F_N\otimes\mathcal M_N^0]^{SU(N)},\\
Z_s(\beta)&=\operatorname{Tr}_{\mathcal H_s}e^{-\beta H_{N,m}},
\qquad
Z_a(\beta)=\operatorname{Tr}_{\mathcal H_a}e^{-\beta H_{N,m}}.
\end{aligned}
\tag{1}
\]

The external matrix fiber carries conjugation. Thus \(Z_a\) is the adjoint multiplicity trace, with no factor \(d\). The same original Hamiltonian acts componentwise on that external factor; all original fermion modes are present. Both traces are unrestricted in configuration space.

Fix \(m>0\) and \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). There is a finite constant \(C_{m,I}\), independent of rank, such that for all sufficiently large \(N\),

\[
\boxed{
-C_{m,I}
\le\log\frac{Z_a(\beta)}{Z_s(\beta)}
\le C_{m,I}N^{3/2}\log(100N),
\qquad\beta\in I.
}
\tag{2}
\]

The lower bound holds for every \(N\ge2\), after enlarging its constant. In particular,

\[
\sup_{\beta\in I}
\left|\frac{\log Z_a(\beta)-\log Z_s(\beta)}{N^2}\right|
\le C_{m,I}\frac{\log(100N)}{\sqrt N}
\longrightarrow0.
\tag{3}
\]

This is an asymptotic equality of two actual finite-rank normalized free entropies. It does not assert that either free-entropy sequence has a limit.

## Growing-index Hardy input

Let \(\lambda_j(X)\) be the ordered collective inertia eigenvalues, without a kinetic factor, and put

\[
\mathcal D_{k,g}=\{X:\lambda_{k+1}(X)>g\},
\qquad
p_N=\lceil4\log(2N)\rceil,
\qquad
1\le k<d,
\qquad k(p_N+1)\le N/2.
\tag{4}
\]

The soft-minimum theorem proves, uniformly in all the parameters in (4) and every \(g>0\),

\[
\int_{\mathcal D_{k,g}}\frac{\|f\|^2}{\lambda_1}\,dX
\le\frac{32}{81N}T[f]+\frac{5000}{g}\|f\|^2,
\qquad
T[f]=\frac1{2N}\int\|\nabla f\|^2.
\tag{5}
\]

It applies to the complete Dirichlet kinetic domain with arbitrary finite auxiliary fiber, including every original fermion and external adjoint component. It also proves density of the equivariant Hamiltonian core away from \(\lambda_1=0\), without adding a boundary there.

The coefficient of \(T\) and the scalar constant in (5) have no factor \(k\). This is the crucial additional content beyond a sum of \(k\) logarithms. The globally smooth regularized spectral function
\(F_\delta=-p_N^{-1}\log\operatorname{Tr}(\mathcal I_X+\delta)^{-p_N}\)
has a convex-weighted logarithmic gradient. Its reciprocal weight \(U_\delta\) satisfies \(U_\delta\ge[2(\lambda_1+\delta)]^{-1}\), while \(|\nabla F_\delta|^2\le8U_\delta\). The low-pair curvature costs \(O(kp_N)U_\delta\); (4) absorbs that cost. The high-weight tail is uniformly bounded by \(1/g\). This explains why the stated constants remain usable when \(k\) grows.

## Uniform adaptive form

The adaptive construction uses only its source Hardy inequality when estimating a chosen open input region. Its word lists, radial and smallest-eigenvalue partitions, exact covariance, and countable ancillary space can all be chosen independently of \(k\) and \(g\). Replace its fixed-third-eigenvalue input by (5), keeping the same map \(V\) on the positive-inertia core. Let

\[
\mathcal L_N=\log(100N),\qquad
B_N=32d/m^2,\qquad
\mathbb H=H_s^{\rm full}\otimes I+I\otimes A,
\qquad
\operatorname{Tr}_{\mathcal A}e^{-uA}<4\quad(u\ge\beta_-/2).
\tag{6}
\]

Here the auxiliary trace includes all sampled word labels and both dyadic shell indices. For every \(0<e\le1\), the resulting exact form isometry satisfies

\[
\begin{aligned}
q_{\mathbb H}[Vf]
&\le(1+\eta_N)q_{H_a^{\mathcal D_{k,g}}}[f]
+c_{N,g}\|f\|^2,\\
\eta_N
&\le e+\frac{C(1+e^{-1})\mathcal L_N}{N}
+\frac{C_{m,I}}{N^2},\\
c_{N,g}
&\le\eta_NB_N
+C_I(1+e^{-1})\mathcal L_N(1+g^{-1}).
\end{aligned}
\tag{7}
\]

All constants in (7) are independent of \(k,g,N\). To make the uniformity explicit, the complete kinetic row before (5) is
\(C(1+e^{-1})\mathcal L_N(1+\lambda_1^{-1})\),
the spectral cutoff costs \(C(1+\lambda_1^{-1})/N\), and the radial cutoff costs \(C/N^2\). The ancillary form is at most

\[
C_I\left[
\mathcal L_N\|f\|^2
+\frac1N\int r_X^2\|f\|^2
+\frac1N\int\lambda_1^{-1}\|f\|^2
\right].
\tag{8}
\]

Inserting (5) in these three expressions gives the kinetic coefficient in (7); their only scalar dependence on \(g\) is proportional to \(g^{-1}\). The original lower bound
\(H+B_N\ge T+Nm^2r_X^2/4\)
absorbs the remaining radial term with coefficient \(O_{m,I}(N^{-2})\). This gives the last line of (7), rather than importing an unspecified constant from a fixed-gap asymptotic statement.

All original multiplication forms, including signed Yukawa, are preserved by the pointwise isometry and square partitions. Strict cap and gap margins justify the target zero extensions on the compact core. The density assertion following (5) then includes the reducible set. Applying (7), after the common shift by \(B_N\), to differences of core approximants extends \(V\) to the whole closed source form. These are the same complete-domain steps as in the adaptive source; their validity uses (5), not a bound on \(k\) separate from (4).

For \(\eta_N\le1\), min–max with \(u=\beta/(1+\eta_N)\), (6), and the original full-singlet energy bound on \([\beta_-/2,\beta_+]\) imply

\[
\log\frac{Z_a^{\mathcal D_{k,g}}(\beta)}{Z_s(\beta)}
\le\log4+u\left[c_{N,g}+\eta_N\mathcal E_{s,m,I}N^2\right].
\tag{9}
\]

No position-restricted Gibbs trace occurs in this form comparison.

## Actual removal of the spectral boundary

The unrestricted adjoint Gibbs localization theorem proves that its actual kinetic mean is bounded by \(C_T(m,I)N^2\). The proof uses an explicit normalized physical trial \(X_1e^{-N\omega r_X^2/2}\otimes\Omega_F\), the ambient oscillator upper trace, and convex temperature secants. Thus it is not a singlet-Gibbs estimate transferred without proof to another sector.

Choose its fixed constant \(a=a_{m,I}>0\), and set

\[
k_N=\left\lfloor\frac{N}{2(p_N+1)}\right\rfloor,
\qquad
g_N=a\frac{k_N+1}{N^2}.
\tag{10}
\]

For sufficiently large \(N\), \(k_N\ge1\), and (4) holds. The elementary floor bounds give

\[
g_N^{-1}<\frac{2N(p_N+1)}a\le C_{m,I}N\mathcal L_N,
\qquad
\frac N{k_N+1}<2(p_N+1)\le C\mathcal L_N.
\tag{11}
\]

The actual Gibbs cutoff theorem at this same \(\beta\) gives

\[
0\le
\log\frac{Z_a(\beta)}{Z_a^{\mathcal D_{k_N,g_N}}(\beta)}
\le C_{m,I}\left(1+\frac N{k_N+1}\right)
\le C_{m,I}\mathcal L_N.
\tag{12}
\]

Its mechanism retains the original numerator: the ambient inverse-trace Hardy bound makes the discarded actual adjoint Gibbs probability at most one half, with cutoff work \(O(N/(k_N+1))\). Entropy localization gives
\((1-p)\log(Z_a/Z_{\rm good})\le h(p)+\beta\langle W_{\rm IMS}\rangle\)
because \(Z_{\rm bad}\le Z_a\). No vanishing discarded probability, uncontrolled tail free entropy, or conditional Gibbs assumption is required.

In (7) take \(e=\mathcal L_N/\sqrt N\), which is at most one eventually. Equations (7), (11) then give

\[
\eta_N=O_{m,I}(N^{-1/2}\mathcal L_N),
\qquad
c_{N,g_N}=O_{m,I}(N^{3/2}\mathcal L_N).
\tag{13}
\]

In particular \(\eta_N\le1\) at large rank. Add (12) to (9), using (13). This proves the upper bound in (2) for the complete unrestricted adjoint trace, at the original mass and inverse temperature.

## Reverse comparison

Put \(D=9d\), and initially take a compact equivariant singlet test away from \(r_X=0\). Define a map into nine unrestricted adjoint copies by

\[
(Jf)_I(X)=\frac{X_I}{r_X}\otimes f(X),
\qquad 1\le I\le9,
\qquad J^*J=I.
\tag{14}
\]

Tensor factors may be reordered to the convention in (1). Conjugation covariance of \(X_I\) and physical equivariance of \(f\) show that every component lies in \(\mathcal H_a\). As a vector of its \(D\) real color coordinates, the coefficient of \(J\) is exactly \(x/|x|\). Consequently

\[
\sum_I\left\langle\frac{X_I}{r_X},
\partial_\alpha\frac{X_I}{r_X}\right\rangle_{\rm HS}=0,
\qquad
\sum_{I,\alpha}\left\|\partial_\alpha\frac{X_I}{r_X}\right\|_{\rm HS}^2
=\frac{D-1}{r_X^2}.
\tag{15}
\]

The first identity is an exact scalar zero, so the kinetic cross term with \(\partial f\) vanishes even with arbitrary fermion coefficients. The ordinary Euclidean Hardy inequality in dimension \(D>2\) therefore gives

\[
\begin{aligned}
T[Jf]
&=T[f]+\frac{D-1}{2N}\int\frac{\|f\|^2}{r_X^2}\\
&\le(1+\alpha_N)T[f],
\qquad
\alpha_N=\frac{4(D-1)}{(D-2)^2}=O(N^{-2}).
\end{aligned}
\tag{16}
\]

All multiplication expectations are preserved. The same Hardy bound and radial cutoffs prove form-core density away from \(r_X=0\); on compact supports the potentials are bounded. The shifted target form estimate then extends \(J\) to the entire original singlet form domain. Hence

\[
q_{\oplus_{I=1}^9H_a}[Jf]
\le(1+\alpha_N)q_{H_s}[f]+\alpha_NB_N\|f\|^2.
\tag{17}
\]

Since \(\alpha_N<1\) for \(N\ge2\), min–max at \(u=\beta/(1+\alpha_N)\) and the established unrestricted adjoint energy upper bound on \([\beta_-/2,\beta_+]\) yield

\[
\begin{aligned}
Z_s(\beta)&\le9e^{u\alpha_NB_N}Z_a(u),\\
\log\frac{Z_s(\beta)}{Z_a(\beta)}
&\le\log9+u\alpha_N\left[B_N+\mathcal E_{a,m,I}N^2\right]
\le C_{m,I}.
\end{aligned}
\tag{18}
\]

This proves the lower bound in (2). The factor nine is the explicit number of target copies, not an omitted adjoint carrier multiplicity. Equations (2)–(3) follow.

## Scope

Both traces in (2) are unrestricted physical multiplicity traces at the same prescribed rank, scalar mass, coupling, and inverse temperature. No metastable selection, matrix cap, fixed inertia boundary, vacuum subtraction, or change of fermion space is present. The result controls the single external adjoint representation.

The constants depend on positive mass and the positive temperature interval. The theorem does not establish uniformity as the regulator is removed, a comparison for all external representations or their actual mixture in the complete rank-defect problem, a sign for its combined leading interaction contribution, existence of the full rank-pressure or energy sequence, energy convergence at every prescribed temperature, or the exact low-temperature law. Equality of two normalized free entropies up to \(o(1)\) does not by itself prove a limit for either sequence or convergence of their temperature derivatives.
