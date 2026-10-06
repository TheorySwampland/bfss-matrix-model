# Curvature scale in the broad heat corollary

The broad-parametrix theorem can be stated with the actual curvature-column size c_curv, rather than locking it to rho/r. This is a substitution in the newly checked argument, not a different derivative estimate:

    sum_[I<J] [D_I,D_J]*[D_I,D_J] <= c_curv² I,
    rho = r c_curv,
    r² >= 2 C_1 c_curv.

The actual precision resolvents and the resulting beta_broad are unchanged. Curvature enters only through the separation condition above. The ordered curl defect is then at most c_curv pq/r. In the near-unit heat corollary, its normalized contribution is at most c_curv/(4r), separately from the remaining C(a,b,L)/sqrt(r).

Thus fixed bounded curvature suffices for a decaying normalized error even if it does not shrink as 1/r. More generally, c_curv(r)=o(r) yields a vanishing normalized scalar allowance, provided all other geometric constants stay fixed. The reference gaps and the near-unit child coefficient have the same estimates. If the preferred main statement retains rho, include this direct corollary so the theorem is not inadvertently reported as requiring an unnecessarily shrinking absolute commutator bound.

This does not control the curvature from the actual child energy or build a global cover. Arbitrary fixed box constants still allow commutators of order r²; those are outside the vanishing-curvature-cost regime. No smallness or derivative bound for the variation of curvature is assumed.
