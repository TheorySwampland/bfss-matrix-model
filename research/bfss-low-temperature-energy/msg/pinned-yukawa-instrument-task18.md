# Yukawa instrument task

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) govern this task. The completed [susceptibility theorem](../work/pinned-susceptibility-control.md) controls Gram sources but leaves physical-point Yukawa susceptibility open. Investigate a genuinely new instrument that conditions the gauge-invariant even multiplication operator F itself, jointly with the scalar Gram entries if useful. Keep completed sources frozen. Write the detailed response and any independent check in uniquely owned messages. Do not redo completed audits.

## Candidate

Take the normalized observable A=F/N^2 and a Gaussian instrument of resolution epsilon=1/N. Equivalently the raw Yukawa operator is resolved on width N. F commutes with all scalar Gram multipliers, V, M, and itself, and its spectral functions preserve the complete physical singlet space and fermion parity. Its quadratic pin would be kappa(F-N j)^2/N^2. A uniformly bounded average actual measurement-energy cost would let the translated two-strength mechanism control genuine-reference Yukawa covariance at O(N^2) and finite coefficient steps O(1/N), while retaining the original instrument law. This implication is promising, but its premise must be proved.

The actual derivative current J_Ia=partial_(x_Ia) F is a quadratic Clifford operator. For fixed I, diagonalizing Gamma^I gives a difference of the color charges of two eight-Majorana sectors. Their highest-weight Casimir suggests sum_(I,a) J_Ia^2 <= C N^3 as an operator. Derive the precise normalization and a rank-uniform bound rather than assuming this observation.

## Essential obstruction to check

Matrix-valued Kraus functions do not obey the scalar IMS identity automatically. Completeness only gives integral[(partial g)g+g(partial g)]=0. The anti-Hermitian connection integral g(partial g) need not vanish because F and partial F do not commute. The nonselective Gaussian channel has a random-unitary representation and equals exp(-ad_F^2/(8 N^2)) with the appropriate Gaussian convention. The differentiated Fourier representation may bound the positive derivative-square term at O(1) after the kinetic factor 1/(2N), but a momentum cross term survives unless separately controlled.

Compute the exact channel action on the full kinetic form and the actual Gibbs measurement work, retaining that connection. Determine whether gauge symmetry, Clifford current algebra, time reversal, thermal passivity, or a corrected measurement construction supplies an O(1) bound. Do not infer it from a generic O(N^2) energy bound: the direct Cauchy–Schwarz cross estimate could be O(N). If only a weaker bound follows, quantify it and identify a concrete new sufficient quantity. A small-rank algebra check of the connection is useful. A bare failure of the scalar IMS shortcut is not a no-go for the instrument.

## Deliverable

Prefer an actual physical instrument theorem with controlled total work, pin, label entropy, and finite branch energies. If work control remains open, give the exact current and connection identities, the strongest justified scaling, and the resulting source-remainder allowance. Do not equate an ambient gauge-invariant density with a density supported on the singlet space. Spectral functions of F preserve the latter, so that part of this candidate is sound.
