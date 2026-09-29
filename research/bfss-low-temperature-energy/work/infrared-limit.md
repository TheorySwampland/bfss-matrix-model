# Infrared limit

This investigation keeps the scalar mass, complete singlet trace, coupling, and limit order in [the problem](../input/problem.md). Its purpose is to test whether the flat direction alone contradicts the proposed limit and to identify an estimate that would control regulator removal. It supplies no proof of the claimed BFSS equation of state and no counterexample to that claim.

## Source

[Catterall–Wiseman, arXiv:0909.4947v1](https://arxiv.org/abs/0909.4947v1), especially §3.3, considers the same type of positive scalar mass and proposes taking large \(N\) before removing it. The local [source](../input/arxiv/0909.4947v1/source/paperV1.tex) at lines 403–431 gives a schematic separation between a term proportional to \(N\log r\) and a finite term proportional to \(N^2\). This is an argument for the prescription, not an estimate uniform in \(N\) proving it. The same source at lines 648–650 explains that smaller regulator masses require larger \(N\) in the numerical extrapolation.

The calculations below are independent algebraic or geometric results. Whenever a result concerns an auxiliary model, that restriction is stated explicitly.

## Auxiliary Cartan calculation

Restricting a wavefunction to exactly commuting matrices does not define a Hilbert subspace of the BFSS problem: the commuting locus has Lebesgue measure zero. Consequently, the following oscillator partition function is neither a lower nor an upper bound on the BFSS partition function. It is useful for checking the often invoked separated-particle entropy argument.

Define an auxiliary model with \(d=9(N-1)\) bosonic coordinates and \(8(N-1)\) complex fermionic modes. Its Hamiltonian is

\[
H_{\mathrm C}=\sum_{j=1}^{d}\left(\frac{p_j^2}{2N}+\frac{Nm^2x_j^2}{2}\right),
\]

and the fermions have zero Hamiltonian. Let \(V\) be the \((N-1)\)-dimensional standard real representation of \(S_N\). The bosonic coordinate space is \(V^{\oplus9}\), the fermionic space is \(\Lambda(\mathbb C^8\otimes V_{\mathbb C})\), and we project onto the invariant subspace of the natural permutation action. With \(q=e^{-\beta m}\), averaging this finite-group action gives the exact formula

\[
Z_{\mathrm C,W}(\beta,m)
=\frac{q^{9(N-1)/2}}{N!}
\sum_{w\in S_N}
\frac{\det(1+w|_V)^8}{\det(1-qw|_V)^9}.
\tag{1}
\]

To obtain (1), use \(\operatorname{Tr}_{\mathrm{Sym}(V_{\mathbb C})}(q^{\mathcal N}w)=\det(1-qw)^{-1}\) for each bosonic copy and \(\operatorname{Tr}_{\Lambda(V_{\mathbb C})}(w)=\det(1+w)\) for each fermionic copy. The bosonic vacuum contributes the displayed zero-point factor; it has not been subtracted.

Every summand in (1) is nonnegative. A real orthogonal matrix has real eigenvalues \(\pm1\) and conjugate pairs, so \(\det(1-qw)>0\) for \(0<q<1\), and the eighth power in the numerator is nonnegative. The identity summand is the full, unprojected trace

\[
Z_{\mathrm C}=256^{N-1}\,[2\sinh(\beta m/2)]^{-9(N-1)}.
\]

Since invariant projection can only reduce a positive trace,

\[
\frac{Z_{\mathrm C}}{N!}\le Z_{\mathrm C,W}\le Z_{\mathrm C}.
\tag{2}
\]

A sharper lower bound for fixed \(m,\beta\) follows from the invariant bosonic and fermionic vacuum:

\[
e^{-\beta m d/2}\le Z_{\mathrm C,W}\le Z_{\mathrm C}.
\tag{3}
\]

Consequently, for fixed \(m>0\),

\[
\frac{\log Z_{\mathrm C,W}(\beta,m)}{N^2}\longrightarrow0
\]

locally uniformly for \(0<\beta<\infty\). These normalized logarithms are convex in \(\beta\), and the secant inequalities for convex functions imply convergence of their derivatives to zero. Therefore the corresponding normalized thermal energy also tends to zero.

An independent direct energy bound is available. For a unit-circle eigenvalue \(z\) of \(w\),

\[
\operatorname{Re}\frac{qz}{1-qz}\le\frac{q}{1-q}.
\]

Every nonzero summand in (1) is positive, and its negative logarithmic \(\beta\)-derivative is at most \(9(N-1)m[1/2+q/(1-q)]\). The energy of their sum is the positive weighted average of these derivatives. The ground-state lower bound then gives

\[
\frac{9(N-1)m}{2}\le
\langle H_{\mathrm C}\rangle_W
\le\frac{9(N-1)m}{2}\coth\frac{\beta m}{2}.
\]

These estimates include the Weyl projection; they do not treat the particles as distinguishable.

For fixed \(N\), the identity is the only permutation with a \((N-1)\)-dimensional fixed space in \(V\). Every other term in (1) has a lower-order pole as \(q\uparrow1\), giving

\[
Z_{\mathrm C,W}(\beta,m)
\sim\frac{256^{N-1}}{N!}(\beta m)^{-9(N-1)}
\qquad(m\downarrow0,\ N\text{ fixed}).
\tag{4}
\]

Thus the familiar \(9(N-1)\log(1/m)\) divergence is subleading compared with \(N^2\) when \(m\) is held fixed first. It cannot by itself force the prescribed planar energy to vanish or diverge. Even in this auxiliary model there is no uniformity in arbitrary joint limits: if \(m_N=m_*e^{-cN}\), with \(m_*,c>0\), (2) implies

\[
\lim_{N\to\infty}N^{-2}\log Z_{\mathrm C,W}(\beta,m_N)=9c.
\]

This is a statement about pressure, not a new energy term: the limiting \(9c\) is independent of \(\beta\), and convexity again yields zero limiting energy density. The problem fixes an iterated limit and does not permit this mass sequence.

## Nonuniformity of separated configuration

The coordinate variance in the unprojected auxiliary model is

\[
\langle x_j^2\rangle_{\mathrm C}
=\frac{1}{2Nm}\coth\frac{\beta m}{2}
\sim\frac{t}{Nm^2}\quad(m/t\downarrow0).
\tag{5}
\]

For fixed \(m,t\), the labeled free-particle width therefore shrinks as \(N^{-1/2}\). One cannot first assume all particles are far apart at fixed \(N\), apply a large-distance approximation, and then regard that approximation as uniform in \(N\).

There is also a direct packing obstruction along the commuting locus. Let the nine-dimensional joint eigenvalue vectors be \(r_1,\ldots,r_N\), with all pairwise distances at least \(L>0\). Balls of radius \(L/2\) about these vectors are disjoint. At most \((1+2R/L)^9\) centers can lie in a radius-\(R\) ball. Taking

\[
R=\frac L2\left[(N/2)^{1/9}-1\right]
\]

shows that at least \(N/2\) centers are at radius at least \(R\), whence

\[
\sum_a|r_a|^2\ge
\frac{NL^2}{8}\left[(N/2)^{1/9}-1\right]^2,
\]

and the scalar regulator energy obeys

\[
\frac{Nm^2}{2}\sum_a|r_a|^2
\ge\frac{m^2L^2N^2}{16}\left[(N/2)^{1/9}-1\right]^2.
\tag{6}
\]

For fixed \(m,L>0\), this grows as \(N^{20/9}\). This exact geometric fact concerns the regulator evaluated on commuting configurations. It does not supply a full trace estimate or a probability estimate for a quantum state; a gauge-invariant neighborhood construction and a bound on its kinetic and transverse contributions would be needed for that purpose. It does show why the fully separated finite-\(N\) region need not remain the typical planar configuration at fixed regulator.

## Block scaling

For a block decomposition with sizes \(n_1+\cdots+n_k=N\), write

\[
X_I=\operatorname{diag}\bigl(Y_I^{(a)}+r_I^{(a)}1_{n_a}\bigr)_{a=1}^k,
\qquad\operatorname{Tr}Y_I^{(a)}=0,
\qquad\sum_an_ar_I^{(a)}=0.
\]

On this block-diagonal locus the scalar mass splits exactly into

\[
\frac{Nm^2}{2}\sum_{I,a}\operatorname{Tr}(Y_I^{(a)})^2
+\frac{Nm^2}{2}\sum_an_a|r^{(a)}|^2.
\tag{7}
\]

Each relative block center has a harmonic frequency \(m\), independently of its effective inertial mass. There are \(9(k-1)\) center coordinates, so their ideal oscillator entropy is at most of order \(k\) at fixed \(m,t\). Even \(k\) of order \(N\) yields a subleading contribution after division by \(N^2\).

The internal \(n\times n\) Hamiltonian inherited from the \(N\times N\) theory has coupling \(g^2=1/N\) and hence block 't Hooft coupling \(\lambda_n=n/N=:x\). The unitary coordinate dilation \(X=x^{1/3}Y\), \(P=x^{-1/3}P_Y\), with unchanged canonical fermions, gives exactly

\[
H^{\mathrm{internal}}_{n;N,m}
\simeq x^{1/3}H_{n,m/x^{1/3}},
\qquad n\ge2.
\tag{8}
\]

The temperature for the standard \(\lambda=1\) block is consequently \(t/x^{1/3}\). Formula (8) is an algebraic scaling identity for the isolated internal block. It is not an identity factorizing the full \(SU(N)\)-singlet trace: the full problem contains transverse modes, the gauge projection, and all configurations between distinct block regions.

One conditional consistency check follows. If an isolated bound block already has the proposed black-D0 free energy, with zero residual entropy and zero ground-state energy density, then writing the energy coefficient as \(C\) gives

\[
\log Z_n(t)\sim\frac{5C}{9}n^2t^{9/5}.
\]

For macroscopic fractions \(x_a>0\), (8) then predicts

\[
\frac{\log Z_{\mathrm{blocks}}}{N^2}
\sim\frac{5C}{9}t^{9/5}\sum_ax_a^{7/5}.
\tag{9}
\]

Since \(\sum_ax_a^{7/5}\le1\), with strict inequality for more than one nonzero fraction, this conditional model favors a single block over macroscopic fragmentation. Counting partitions or assignments of \(N\) labels contributes at most \(O(N\log N)\) to the entropy and does not change a strict \(N^2\) comparison. Equation (9) is not a proof of dominance: it assumes the equation of state to be proved, excludes any unknown competing phase, and does not uniformly cover fractions \(x_a\to0\), where \(t/x_a^{1/3}\) leaves the assumed low-temperature regime. It shows why channel-counting alone does not establish a contradiction to a single-block planar law.

## A sufficient energy estimate

The scalar-radius condition controlling pressure is derived in [Pressure limit, Mass derivative](pressure-limit.md#mass-derivative). It allows an integrable planar term plus a finite-\(N\) term proportional to \(1/(Nm^2)\), which disappears when \(N\) is taken first. The direct energy criterion below is distinct: it can establish mass removal assuming fixed-mass energy convergence, without requiring a unique pressure or its differentiability after either limit.

Set

\[
\kappa=m^2,\quad R^2=\sum_I\operatorname{Tr}X_I^2,\quad
r_N(\beta,\kappa)=\frac{\langle R^2\rangle_{N,\beta,\kappa}}{N},\quad
\varepsilon_N(\beta,\kappa)=E_{N,\sqrt\kappa}(1/\beta).
\]

Differentiating the confining finite-\(N\) heat trace at positive \(\beta,\kappa\) gives

\[
\varepsilon_N(\beta,\kappa_1)-\varepsilon_N(\beta,\kappa_2)
=-\frac12\int_{\kappa_1}^{\kappa_2}C_N(\beta,\kappa)\,d\kappa,
\qquad 0<\kappa_1<\kappa_2,
\tag{10}
\]

where

\[
C_N(\beta,\kappa)
:=\partial_\beta[\beta r_N(\beta,\kappa)]
=r_N-\frac\beta N\operatorname{Cov}_{N,\beta,\kappa}(R^2,H_{N,\sqrt\kappa}).
\tag{11}
\]

For example, (10) follows by differentiating the finite-\(N\) identity \(\partial_\kappa p_N=-\beta r_N/2\) and using \(\varepsilon_N=-\partial_\beta p_N\). All differentiation occurs before taking a limit. The covariance in (11) is well-defined and real because the Gibbs state commutes with \(H\); no assumption that \(R^2\) commutes with \(H\) is needed for this temperature derivative.

Suppose the full-sequence planar energies exist finitely at each sufficiently small positive mass. Choose \(\kappa_*>0\) within that interval, independently of \(N\). A sufficient additional condition for their zero-mass limit is the following bound with \(A(\beta)<\infty\) independent of \(N\) and \(B_N(\beta)\ge0\):

\[
|C_N(\beta,\kappa)|
\le A(\beta)\kappa^{-\alpha}+\frac{B_N(\beta)}{\kappa},
\qquad 0<\kappa\le\kappa_*,\quad 0\le\alpha<1,\quad B_N(\beta)\longrightarrow0.
\tag{12}
\]

Integrating at fixed masses yields

\[
|\varepsilon_N(\beta,\kappa_1)-\varepsilon_N(\beta,\kappa_2)|
\le\frac{A(\beta)}{2(1-\alpha)}
\left(\kappa_2^{1-\alpha}-\kappa_1^{1-\alpha}\right)
+\frac{B_N(\beta)}2\log\frac{\kappa_2}{\kappa_1}.
\]

Taking \(N\to\infty\) first eliminates the last term. The planar energies are then Cauchy as \(m\downarrow0\), with modulus at most

\[
\frac{A(\beta)}{2(1-\alpha)}\left|m_2^{2(1-\alpha)}-m_1^{2(1-\alpha)}\right|.
\]

The distinction between the radius response and the mixed covariance response is visible already in the unprojected auxiliary model. There,

\[
r_N=\frac{9(N-1)}{2N^2m}\coth z,
\qquad
C_N=\frac{9(N-1)}{2N^2m}\left(\coth z-z\operatorname{csch}^2z\right),
\qquad z=\frac{\beta m}{2}.
\]

At fixed \(N,\beta\), \(r_N\sim9(N-1)/(N^2\beta m^2)\) as \(m\downarrow0\), whereas

\[
C_N\longrightarrow\frac{9(N-1)\beta}{6N^2}.
\]

The leading classical radius divergence cancels from the energy response. This cancellation in the auxiliary model gives no estimate for the interacting BFSS covariance.

Condition (12) has not been established here for the interacting full singlet trace. Its proof would control the second limit, conditional on the first; it would not by itself establish the low-temperature exponent or coefficient, and it does not select a metastable sector.

## Remaining obstacle

The flat direction by itself supplies no rigorous negation of the proposed iterated limit. The ideal Cartan calculation shows why its entropy can be subleading, while the packing estimate shows why the finite-\(N\) separated region is not uniform in \(N\). The decisive unresolved issue is a uniform decomposition or estimate for the full quantum trace that controls transverse excitations, all block sizes, and the radius and covariance response in (11)–(12), without assuming the claimed equation of state. No such BFSS estimate is proved in this note.

## Verification

An independent collaborator checked the auxiliary trace formula, its positivity bounds, the fixed-\(N\) pole, the packing constant, the block dilation, and the direct energy criterion (10)–(12). That review supplied the direct projected-energy bound above and confirmed the cancellation in the auxiliary mixed response. These checks verify the stated calculations and conditional criterion, not an auxiliary-model comparison theorem or the unproved BFSS estimate (12).
