# Full-rank resolution for the separated reference

The new Haar estimate, if independently confirmed, appears to remove the final extreme-ratio loss in the separated-reference comparison by choosing the instrument resolution epsilon=1/N for this theorem. The completed instrument and pinned Gibbs estimates allow every positive resolution; epsilon=1/n is not a required hypothesis of their exact identities.

At epsilon=1/N, the actual radius estimate gives e_epsilon=5<R²>/(2N)=O(1), the mean pin energy is at most 225 kappa/2, and C_lat=(1+sqrt(pi/(beta kappa)))^45. Therefore the complete recorded pinned divergence D(p||r)+sum_j p_j D(rho_j||Gamma_j^pin) is O(1), uniformly in both N and n<N. After the proposed Haar separation, the sum of branch divergences to the genuine physically restricted separated-pin reference is at most C_0+C_1 n. Data processing to any fixed corner-plus-boundary channel then costs O(1/n) after division by n², for all N>n, without replacing that true reference marginal by a lower-rank Gibbs state.

The same variant seems compatible with retaining the classical label term. Define r_j^sep=Z_j^sep/sum_k Z_k^sep. Since the separated pin dominates the original pin pointwise on the ambient configuration space, its physical form restriction also dominates. Hence each Z_j^sep≤Z_j^pin and the sum is finite. Directly subtracting the two recorded relative-entropy identities gives

    D(Omega || Xi_sep) - D(Omega || Xi_pin)
      = beta * mean(separated pin - original pin)
        + log(sum Z_sep / sum Z_pin)
      <= beta * mean(separated pin - original pin).

Thus D(p||r_sep) and all branch divergences can remain together in the O(n) bound. The corresponding partition-sum pressure sandwich differs from the original one by at most O(n) unnormalized at this resolution. Establish the countable finiteness before using the identity, as in the completed pinning proof.

This refinement concerns the genuine recorded and reduced-reference divergences. It does NOT automatically improve the earlier all-rank transfer of the full K expression: the separate entropy allowance H_J=O(log N) at this finer resolution is not uniformly O(log n) when N/n is unbounded. Keep that distinction explicit. It also does not factor the physically restricted separated pin, remove the original mixed Hamiltonian, or identify its marginal with a canonical lower-rank Gibbs state.

The root checked the new Haar proposal's projection moments, eight-factor physical gradient, and polarization scales directly and found no apparent error. Its already assigned independent audit should finish rather than being restarted. The resolution choice above is new and can be checked together with the resulting reference theorem.
