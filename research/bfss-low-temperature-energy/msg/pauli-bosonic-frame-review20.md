# Auxiliary bosonic frame review

Lacia independently checked every equation and proof paragraph in [the ten-equation frame derivation](pauli-bosonic-frame20.md). The complete entry and problem were read, and the established tensor-color oscillator identification is reused. All ten displays pass. This review covers the discrete reference state, the actual full-group map and its quadratic transport, and the nonzero full physical image. It does not establish interaction control.

| Equation | Independent check | Result |
| --- | --- | --- |
| (1) | The central signs of the quaternion representatives act trivially on the adjoint oscillator/exterior space, giving the stated four-element group. | Pass |
| (2) | The double-occupation normalization is exactly the square root of two; the other occupations are distinct and normalized. Every state has auxiliary number two. | Pass |
| (3) | The three off-diagonal occupation pairs have the three nontrivial characters; the squared first mode is trivial. The character sum gives four orthogonal orbit vectors. | Pass |
| (4) | Source and auxiliary actions factor under this actual target subgroup. All nonidentity overlaps vanish, leaving the identity contribution divided by four. | Pass |
| (5) | Expanding the projection gives one orthogonal auxiliary character vector for each source character projection, with no remaining factor. | Pass |
| (6) | Full singlets are subgroup singlets, so the full map factors through the partial isometry with coefficient one half. The Gram bound follows. | Pass |
| (7) | The fixed auxiliary occupation shifts every source bosonic number block by two; the finite-dimensional polar decomposition preserves this shift and fermion number. | Pass |
| (8) | The rank difference gives auxiliary zero-point energy \(27m/2\); the fixed excitation adds \(2m\), for total \(31m/2\). | Pass |
| (9) | The unique invariant symmetric adjoint bilinear form gives precisely the normalized sum of squared creation modes. | Pass |
| (10) | Only the first double-occupation term overlaps that invariant vector. The unique zero-source-number block makes the Gram eigenvalue and global polar image exact. | Pass |

The subgroup projection succeeds with probability one quarter for every source density matrix. Its normalized output is an isometric image, retaining the original entropy and coherences. Tracing out the auxiliary character label would dephase source characters, but that trace is not part of this construction. The partial output is only subgroup invariant; the full target singlet operation remains necessary.

The quadratic statement extends from finite oscillator vectors by the spectral decomposition of the nonnegative number operator. It preserves kinetic plus mass energy, not the two terms separately. A source number block and its target shifted block are finite dimensional, including the complete fermion space, so there is no unbounded inverse-Gram assumption in this argument.

For the vacuum check, each squared creation mode has norm squared two. Thus the normalized target invariant has squared norm one, and its overlap with the auxiliary squared first mode is \(1/\sqrt{M^2-1}\). The coefficient one half in the reference state gives the claimed projection amplitude. Gauge transformations preserve the individual spatial species, so no other two-boson spatial sector enters. The one-dimensional source block then proves the asserted action of the global polar map, rather than only that of a separately restricted polar decomposition.

The result removes the vacuum auxiliary state's discrete selection mechanism. It does not show that the full Gram support is the identity or that the full projection avoids other selection losses. The complete interaction cost and original thermal limits remain open. No additional numerical verification is needed for these exact finite-group and oscillator identities.
