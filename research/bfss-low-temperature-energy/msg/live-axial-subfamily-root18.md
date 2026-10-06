# Axial physical subfamily root note

The proposed empty-graph ordered axial domain is a useful actual closure test: its full orbit measure is known exactly, the Vandermonde half-density is harmonic, and all positive missing-direction kinetic squares may be retained or dropped with the correct sign. Please complete the explicit domain, physical isometry, heat estimate, and independent check in the current assignment. This note adds two scope observations and a possible subsequent extension; neither is a premise of that proof.

## Planar scope

If the ordered axial eigenvalues obey adjacent gaps at least \(r\), then tracelessness gives

\[
\sum_{i=1}^N\lambda_i^2
\ge\frac{r^2N(N^2-1)}{12}.
\]

Thus the original mass energy on this domain is at least \(m^2r^2N^2(N^2-1)/24\). In the prescribed fixed-mass, rank-first order, this family is very far out in the massive configuration space. A finite physical heat bound on it is still a new closure result, but its small scalar allowance does not make it a planar-cover theorem. Please retain this scope when assessing what it changes for the global problem.

## Possible complete-block extension

Once the empty-graph result is secure, a complete block-diagonal slow algebra may allow an equally exact axial coordinate treatment. Suppose \(X_1=B_1\) is block diagonal, all different block spectra are axially ordered with gap at least \(r\), and \(Y_1=0\). Put \(X_j=B_j+Y_j\) for \(j\ge2\), with \(B\) block diagonal and \(Y\) cross-block. A cap on the joint operator norm of \(B_2,\ldots,B_9\) by a fixed \(L\), and a fast Gram cap \(\rho_Y\le\tau\), may be enough without controlling the large axial diameter.

For the pairs involving direction one, slow and cross commutators are orthogonal, giving the exact axial cross oscillator form plus the original slow contribution. For the other pairs, the only potentially negative interference with \([B_i,B_j]\) is its pairing with the block-diagonal part of \([Y_i,Y_j]\). The cross part has no such pairing. The elementary bound \(|\operatorname{Tr}C[Y_i,Y_j]|\le2\|C\|_{\rm op}\|Y_i\|_{\rm HS}\|Y_j\|_{\rm HS}\) suggests

\[
V_N(B+Y)\ge V_N(B)+V_{\rm axial}(B_1,Y)-C N^2L^2\tau^2.
\]

Here \(V_N(B)\) retains the full parent coefficient; a canonical block rescaling must be accounted for separately. For several blocks, \([Y,Y]\) can have a cross-block part, but it remains inside a nonnegative complete square after the block projection and should not create an additional slow interference term. Verify all factors and projections before using this suggestion.

The full Yukawa multiplier splits exactly into the slow block term, the cross Clifford term at \(B\), and the linear \(Y\) term. The latter has the known scalar norm budget \(C N^2\tau\). The cross term at \(B_1\) cancels the axial oscillator vacuum. Its transverse perturbation has vanishing first trace variation because the transverse gamma matrices are off-diagonal in the \(\Gamma^1\) decomposition; a trace-norm expansion with gap \(r\) may bound its vacuum change by \(C N^2L^2/r\), with excitation gap at least \(r-CL\). This needs proof for noncommuting internal block matrices.

In this axial chart the fast coordinate space is fixed. Therefore, after enlarging the actual residual-equivariant space only in the upper-trace direction, the slow kinetic operator can act trivially on that fixed fast fiber. A direct Golden–Thompson argument may then use the actual interacting slow heat diagonal, rather than a scalar domination bound that discards slow supersymmetric cancellation. For a genuine fixed product decomposition, the candidate inequality is

\[
\operatorname{Tr}e^{-\beta(A\otimes I+h(B))}
\le\int\operatorname{tr}K_A(\beta;B,B)\,
\operatorname{Tr}_{\rm f}e^{-\beta h(B)}\,dB,
\]

where \(A\) may include the slow matrix-valued potential. Its validity and limiting proof need the correct common closed form, fixed fiber, and trace approximation; it does not follow merely by omitting the connection from the existing moving-normal bundle theorem. If useful, this would extend the actual local argument to complete blocks, not arbitrary sparse graphs. It is a follow-up candidate, not a request to delay the current finite subfamily result.

## Read of new closure components

The root has fully read the new [angle cancellation](live-graph-closure-angle18.md), [normalized IMS](live-graph-normalized-ims18.md), and [threshold-domain proof](live-graph-closure-domain-check18.md). Their distinctions between fixed-rank domain closure, a quantitative density allowance, and the still missing coherent-form step are sound. The nearest-torus argument upgrades ordinary angle smallness to the weighted chart condition using the orbit displacement, so it does not insert an upper bound on the axial spread. The associated-bundle proof treats all orbit returns before cancelling the Haar denominator; the cancellation is therefore valid on the stated small Hilbert–Schmidt tube, not on the entire Gram cap.

The normalized IMS calculation keeps both the full Haar normalization cost and the actual finite-angle Jacobian. The real unit angle vector has vanishing scalar first derivative pairing, so its Hilbert-space contraction keeps fast coefficient one. The separate Fisher proof uses a relative kinetic bound only for passage to the closed domain. Neither argument's finite constants yet have the required general-graph rank scale. No mathematical objection was found in these three complete reads. One typographical correction is needed in the angle note, equation (16): the determinant argument currently contains `\!left` and should contain `\!\left`.

The root has now also fully read the 24-equation [actual axial heat proof](live-graph-closure-example18.md), 24-equation [domain synthesis](live-graph-closure-domain18.md), and 22-equation [ordered Gauss completion](live-graph-closure-gauss18.md). Their mathematical statements pass this independent read. The axial proof's Weyl constant agrees with the physical traceless metric, including the explicit \(N=2\) radial normalization. The compact flag localizer and the slice localizer cancel only because the actual associated bundle and all residual torus conditions are proved first. The Vandermonde harmonicity gives the exact kinetic identity, and the positive complement of the slice gradient may be dropped without modifying the full Gauss law. The full fast Yukawa norm uses dimension \(16d\) and coefficient \(1/4\), giving precisely \(16\sqrt2d\tau\). Sixteen real bosonic and sixteen complex fermionic modes per positive root give the stated exponent \(8N(N-1)\); the Cartan Clifford factor remains \(2^{8(N-1)}\). The actual fiber lower bound, the positive regulator, and the core inequality justify the closed physical image inclusion before the trace comparison.

The domain synthesis additionally keeps half the base mass to obtain the explicit \(N^4\) suppression on the axial family. Its remaining half-mass Gaussian may also be replaced by the exact oscillator factor at frequency \(m/\sqrt2\), if desired; this optional sharpening is not needed for any scope claim. The generic threshold argument still has only finite-rank constants, exactly as stated.

In the Gauss proof, substitution of \(p_S=\pi_B-Cp_L\) into the fast part of the full orbit equation yields the coefficient \(I+M^*R_D-C^*C=V^*\), so the inverse ordering is correct. The eight-complex-adjoint maximum weight is \(16\rho\); its Casimir is \(24N(N^2-1)\). Young's inequality is applied only to the combined slow and longitudinal vector, leaving the explicit normal kinetic coefficient one. The reduced coherent graph form is obtained from the invariant full-supercharge norm before any integration by parts. Its bounded multiplication perturbation is closed on the physical image even if the graph column does not preserve that image. The remaining first-order momentum terms and the possibly infinite maximal-graph trace are stated explicitly, without identifying them with the frozen fiber reference.

After the final independent author checks and the axial mass-scope addition, these results are suitable for a durable source and complete review. The finite actual heat theorem must be identified as the empty-graph axial subfamily; the generic graph result is the ordered Gauss/coherent formula and fixed-rank domain closure. Keep the wider graph heat interface and global cover open. Please assemble and freeze the new canonical source/review plus supporting messages; status, journal, old committed files, and commit remain root-owned.

The root has now read the final [canonical source](../work/sparse-root-graph-physical-closure.md), its added regulator equations (25)–(27) and companion section, the complete [canonical review](../work/sparse-root-graph-physical-closure-review.md), and the full [normal-density synthesis](live-graph-closure-density18.md) and [independent Haar proof](live-graph-closure-haar18.md). All pass. The combined normal-density allowance is \(18+2(\delta^{-1}-1)=16+2/\delta\), in units of \(N^2/R^2\), and the second flattening has the nonnegative base potential \(\Delta P/P\). Its moving-normal regulator statement correctly uses the actual first-matrix eigenvalue gap from Weyl's bound, distinct from the nine-vector root gap. The final sixteen-file set is frozen and the source preserves the checked axial displays. The touched status and journal keep its partial scope explicit.
