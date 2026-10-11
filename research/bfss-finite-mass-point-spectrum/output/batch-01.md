# Initial research batch

Date: 2026-10-12. **The existence question remains open.** This batch supplies a precise candidate scale, a localization obstruction to its simplest quantum realization, and a large-rank limitation of the accepted angular confinement method. The new deductions have not been independently reviewed.

## Main conclusion

The principal SU(2) embedding in SU(N) explains how the required scale can arise without changing the canonical coupling. Its trace index is

\[
 \kappa_N=\frac{N(N^2-1)}6,
\]

and separate quantization of its collective variables gives

\[
 h_N^{\rm tr}\simeq\kappa_N^{-1/3}h_2.
\]

For any accepted positive SU(2) eigenvalue \(E\), the resulting *truncated* level obeys \(2N\varepsilon_N^{\rm tr}\to2\,6^{1/3}E\). A general SU(2) embedding has this finite formal mass only along subsequences containing a macroscopic irreducible summand. This is a concrete mechanism and normalization, not an eigenvector construction for the full operator. [Complete derivation](../work/channel-scaling.md).

There is a stronger obstacle than the absence of an adiabatic gap. The formal collective coordinates have raw radius \(r=O(\sqrt N)\). By contrast, the local fermion bound and a compact-support uncertainty estimate force every exact eigenvector in a fixed target mass window to put at most \(O(N^{-4})\) probability inside a sufficiently small multiple of \(N^{5/6}\). This statement requires no finite global radius moment. A narrow collective wavefunction therefore cannot approximate the sought eigenvectors in norm. [Interior localization theorem](../work/interior-escape.md).

## Derivation map

| Question | Result |
| --- | --- |
| Can the omitted modes simply be frozen? | No rank-driven separation appears. A fixed principal matrix harmonic \(\ell\ge2\) has frequency \(\sqrt2|s|\kappa_N^{-1/3}\sqrt{\ell(\ell+1)}\), hence finite excitation energy on the mass scale. A frozen transverse Gaussian has variance \(O(N^2)\), and an explicit quartic vacuum-to-four-quantum matrix element survives after multiplication by \(2N\). [Scale](../work/transverse-scale.md), [coupling](../work/transverse-coupling.md). |
| Can large Spin(9) weight remove every breakup channel? | For \(N\ge5\), four independent Cartan vectors and the center Clifford module supply every Spin(9) type; permutation projection preserves a localized copy. Accepted test lifts yield zero essential threshold in each exact rotation sector. Thus no entire isotypic restriction has compact resolvent. [Proof](../work/rank-geometry.md). |
| Does the threshold theorem imply massive-window exclusion? | It gives a common exterior Hardy coefficient, but a rank-dependent starting radius and no far-tail exclusion. The exact rotation identity and conditional virial bound constrain radius rather than positive energy. [Analysis](../work/uniform-exclusion.md). |
| Would arbitrarily accurate mass-scale quasimodes settle the question? | No. An explicit nonnegative comparison family loses its embedded eigenvalue at every nonzero coupling despite norm-resolvent convergence and arbitrarily small quasimode residual. [Proof](../work/eigenstate-extraction.md). |
| Does block separation redshift a fixed rank-two eigenvalue? | No. Its internal energy stays fixed, giving mass squared \(2NE\to\infty\). Macroscopic zero-energy blocks do have relative kinetic energy \(O(1/N)\), but that is a scattering channel. [Calculation](../work/channel-scaling.md#separated-block). |

## What remains

No \(N\ge3\) positive point eigenvalue is claimed by this batch. The rank-five result establishes a zero essential threshold in each sector, not absence of positive point spectrum or a positive-energy Weyl theorem in every sector. The interior estimate leaves states at larger radius, including states without finite second moment, within the original target.

The most useful next affirmative step is a full quantum construction at the collective mass scale whose broad transverse support is controlled and whose finite-rank spectral atom is retained. The most useful next negative step is a rigorous dynamical channel estimate that excludes an exact non-radiating eigenvector in the shrinking window. Representation availability alone does not establish that coupling. The conditional Feshbach interface in the [extraction note](../work/eigenstate-extraction.md#open-channel-condition) identifies the distinction.

The [status document](../STATUS.md) is the continuation entry after re-reading the unit's mandatory `ENTRY.md`. The [source record](../work/source.md) preserves version, authority, and the scope of each imported result.

## Validation scope

The quadrupole trace and commutator formulas were checked with exact rational ladder sums at every rank from 3 through 20, and the interior constants \(3/8\) and \(16/57\) were checked by exact rational arithmetic. These checks support the normalization; the all-rank claims rely on the displayed derivations. Local document links were checked. No numerical spectral computation or separate independent proof review was performed.
