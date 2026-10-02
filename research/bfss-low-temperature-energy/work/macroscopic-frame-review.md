# Macroscopic frame review

This is a complete independent review of [Macroscopic frame obstruction](macroscopic-frame-obstruction.md), including all 15 numbered equations and the full macroscopic projection interval. The verdict is **pass**. The complete [entry](../ENTRY.md), addendum, [finite approximation](expander-free-approximation.md), its [review](expander-free-review.md), and the [tree witness](tree-normal-frame-obstruction.md) were read. The original [Kato frame convention](normal-screen-frame.md), [adaptive coordinate definition](normal-screen.md#contraction-and-static-squeeze), and [Gibbs irreducibility event](gibbs-block-irreducibility.md) were also checked against the claims used here.

The review independently verifies the full finite construction and endpoint transfer. It does not infer positive Gibbs probability for the constructed sequence or a failure of a Gibbs-average estimate.

## Equation coverage

| Source equation | Independent check | Verdict |
| --- | --- | --- |
| (1)–(2) | Fixed parameters, full macroscopic interval, corner and spectator constraints, and the actual compressed adaptive map | Pass |
| (3)–(6) | Additional expander, tracelessness, radial margin, uniform coefficient bounds, and unchanged rectangular gap | Pass |
| (7)–(11) | Projection identities, compression variance, complement symmetry, and the constant \(K_0\eta/30\) | Pass |
| (12) | Restricted rank interval, explicit \(185/504\) factor, and the separate \(q=n\) limitation | Pass |
| (13)–(14) | Exact reducing-subspace preservation of the full Kato path, endpoint, and compressed fractional power | Pass |
| (15) | Tree witness normalization, both matrix norms, simultaneous transfer errors, and divergence with all parameters fixed | Pass |

## Bulk modification

For each of the first six coordinates, tracelessness of the added expander gives
\[
\operatorname{Tr}[(aD_I+\alpha_I1_m)^2]
=a^2\operatorname{Tr}D_I^2+m\alpha_I^2,
\qquad
\operatorname{Tr}C_{I,\ell}+m\alpha_I=0.
\]
There is no cross term, and \(\|C_{I,\ell}\|\le2\) implies
\[
\sum_{I=1}^6\operatorname{Tr}C_{I,\ell}^2\le24k,
\qquad
\frac1m\sum_{I=1}^6(\operatorname{Tr}C_{I,\ell})^2
\le\frac{24k^2}{m}.
\]
With \(a^2=K_0/12\) and \(r_0^2=K_0/2\), the added bulk radius coefficient is \(3a^2+r_0^2=3K_0/4\). Since \(k/n\to0\), the two low-block contributions are \(o(n)\), and a positive fraction of the permitted \(K_0n\) radius remains. Deleting finitely many initial terms therefore establishes the stated bound for any fixed \(K_0>0\).

The source retains the original seventh-coordinate construction, including odd \(m\). Its two nonzero amplitudes are \(r_0\sqrt{m_-/m_+}\) and \(-r_0\sqrt{m_+/m_-}\), with \(m_++m_-=m\). Their multiplicities are \(m_+\) and \(m_-\), respectively. The padding block has trace zero, the trace of its square is \(r_0^2m\), and its least squared eigenvalue is at least \(r_0^2/2\). Introducing a zero padding eigenvalue instead would not justify the same rectangular gap; the source does not make that replacement.

Every corner coefficient remains block diagonal for the low-row/padding decomposition. Consequently the rectangular form is an orthogonal direct sum. The low-row part is unchanged and has the spectator-derived gap \(3/10\). The padding part receives at least \(r_0^2/2=K_0/4\) from coordinate seven alone, because \(B_7=0\). No commutation among the different corner coefficients is needed: every other contribution is a nonnegative squared norm. This proves the full gap \(c=\min\{3/10,K_0/4\}\), not only a gap on the witness subspace.

The additional expander is required only to satisfy its deterministic finite-dimensional bounds. It needs no local word model and no probabilistic independence from the spectator. Its existence at every sufficiently large padding dimension follows from the same finite expander construction already checked in the approximation review. The coefficient bound \(2a+2k/m\), together with the seventh-coordinate bound, is uniform along the selected sequence.

## Projection interval

Let \(R=P_{00}\) and \(Q=P_{11}\) be the two diagonal blocks of a rank-\(s\) projection. Besides the identities in source (8), there is the exact identity
\[
\operatorname{Tr}Q^2
=s-2\operatorname{Tr}R+\operatorname{Tr}R^2.
\]
It follows from \(R^2+P_{01}P_{10}=R\) and \(Q^2+P_{10}P_{01}=Q\). Since \(0\le R\le1_k\), it gives \(\operatorname{Tr}Q^2\ge s-2k\). Also \(0\le\operatorname{Tr}Q\le s\). These statements prove
\[
\operatorname{Var}_m(Q)
\ge s-2k-\frac{s^2}{m}.
\]
For every \(\eta n\le s\le n/2\), division by \(s\) gives the common lower bound
\[
1-\frac{2k}{\eta n}-\frac{n}{2(n-k)}
\longrightarrow\frac12.
\]
Thus the lower bound \(s/3\) holds simultaneously for all projections in that half interval once the rank is sufficiently large. Replacing \(P\) by \(1-P\) preserves every commutator norm and brings every remaining rank in \([\eta n,(1-\eta)n]\) into that half interval.

For \(I\le6\), the padding-padding block of the commutator is exactly \(a[D_I,Q]\). Hilbert–Schmidt orthogonality of matrix blocks excludes cancellation with any low-row or cross-block term. Therefore
\[
\sum_I\|[\widehat A_I,P]\|_2^2
\ge a^2g_D\operatorname{Var}_m(Q)
\ge\frac{a^2g_D\eta n}{3}
=\frac{K_0\eta}{30}n.
\]
This argument applies to arbitrary complex orthogonal projections and does not select a preferred color basis for them.

In the separate interval \(q/2\le s\le q\), the assumptions \(n\ge2q\) and \(k/q\le1/32\) give
\[
1-\frac{2k}{s}-\frac{s}{m}
\ge1-\frac18-\frac{32}{63}
=\frac{185}{504}>\frac13.
\]
Thus source (12) has the stated constants. The full fixed-\(\eta\) result does not need \(n\ge2q\). In particular it remains valid for \(q=n\): the exactly invariant blocks have ranks \(k=o(n)\) and \(n-k\), outside the fixed macroscopic interval eventually. The wider interval \([q/2,q]\) would include the padding projection at \(q=n\), which is why the source correctly keeps these two assertions separate.

## Reducing subspace

Let \(\Pi_0\) be the row projection onto the low corner block. Left multiplication by every old and new corner coefficient commutes with \(\Pi_0\), and right multiplication by each spectator coefficient does so automatically. The low-row space is therefore a reducing subspace for every rectangular component, with identical restricted old and new operators.

This equality persists through each part of the actual imaginary-coordinate path. The coordinate inclusions preserve the row decomposition; the Gram operator, its resolvent, and the path projections split into the corresponding blocks. Their derivatives and commutators split as well. The two Kato evolution equations have identical low-row coefficients and identical initial conditions, so their low-row propagators coincide. Their norm limits at the infinite endpoint, and hence the specified frames, coincide there exactly.

The adaptive multiplication operator also reduces the row decomposition. Its low part depends on \(\sum_{I\le6}C_{I,\ell}^2\), with zero contribution from coordinate seven, and is unchanged. Consequently the full compressed operators \(\widehat V^*\widehat{\mathcal P}\widehat V\) and \(V^*\mathcal PV\) reduce the intrinsic low-row space and agree on it. Their common positive lower bound is \(\omega^2\). Functional calculus therefore gives equality of their negative quarter powers on that subspace. This establishes both equalities in source (14) at each finite rank, rather than only an asymptotic agreement of scalar approximations.

## Witness

The tree tuple is supported in the radius-\(R\) word ball in both indices: every nonzero term in its definition corresponds to an edge whose two endpoints lie in that ball. Each component is anti-Hermitian. For each generator, the sum of its two column squares is
\[
\frac12(D_j^2+U_jD_j^2U_j^*)\le1.
\]
The total column norm is therefore at most \(\sqrt3\); anti-Hermiticity makes each row square equal to its column square, proving the same row bound.

The exact divergence of this tuple is \(h_R=4\mathbf1_{\{|x|<R\}}+2\delta_e-\mathbf1_{\{|x|=R\}}\). The root Green value and sphere count in the tree source give total shell occupation \(1/4\), hence weighted shell occupation at most \(2+1/4=9/4\). Its Poisson jump estimate gives interior probability at least \(1/2\) up to time \(R/12\). Applying the inverse-square-root integral therefore produces the stated root lower bound
\[
\frac{2}{\sqrt{3\pi}}\sqrt R-\frac9{4\sqrt\pi}.
\]
Division of the input by \(\sqrt3\) yields exactly
\[
b_R=\frac{2}{3\sqrt\pi}\sqrt R-\frac9{4\sqrt{3\pi}}.
\]
The sign of the ninth-coordinate phase has already been checked against the original Kato convention; its modulus gives the same lower bound.

Multiplication on the left and right by the two embedding isometries preserves both input tuple norms. For example, column squares are conjugated by the right isometry, while row squares are conjugated by the left isometry. Hilbert–Schmidt convergence of each output tuple bounds both its matrix row and column norm errors. The growing compressions of the infinite output converge in Hilbert–Schmidt norm as well.

Fixing \(R\) first therefore allows one finite approximation to make both the frame and adaptive errors smaller than one. The exact low-row identities then preserve those outputs under the bulk modification. Since either output norm dominates the norm of its ninth component, all four inequalities in source (15) follow. The scalar adaptive factor is \((\omega^2+3\kappa)^{-1/4}\), fixed and positive. Sending \(R\) to infinity after this finite selection proves both endpoint failures with \(K_0,\zeta,\eta,\omega,\kappa\) fixed.

## Gibbs event

The actual Gibbs theorem bounds the union of the event \(R^2>K_{\rm G}n\) and the existence of a macroscopic projection whose leakage is at most \(\varepsilon_{\rm G}\sqrt n\). Enlarging the radial threshold and decreasing the leakage threshold makes this bad event a subset of the original bad event. Its probability upper bound is therefore preserved.

For the constructed sequence, the squared leakage divided by the corner rank \(n\) is at least \(K_0\eta/30\). The strict choice
\[
0<\varepsilon_{\rm G}'<\varepsilon_{\rm G},
\qquad
(\varepsilon_{\rm G}')^2<K_0\eta/30
\]
places every constructed tuple, for sufficiently large rank, outside the bad leakage event even though that event uses a non-strict inequality. The choice \(K_{\rm G}'\ge\max\{K_{\rm G},K_0\}\) similarly places it outside the bad radial event. Thus the claimed membership in a compatible legitimate Gibbs good event is correct.

This set inclusion supplies neither positive Gibbs mass for the selected tuples nor a lower bound for the mass of their neighborhoods. Accordingly, the source proves failure of a uniform pointwise endpoint estimate on the displayed deterministic class, including its full macroscopic irreducibility restriction. It leaves a Gibbs-average estimate, finite-\(p\) control, another frame or carrier, and all full BFSS thermal limits open.
