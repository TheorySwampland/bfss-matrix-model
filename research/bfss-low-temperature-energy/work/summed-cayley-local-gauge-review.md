# Summed Cayley local gauge review

The complete [source](summed-cayley-local-gauge.md), its twenty-three numbered equations, the [entry](../ENTRY.md), the [problem](../input/problem.md), the [normal frame](normal-screen-frame.md), the [charged obstruction](adaptive-charged-derivative-obstruction.md), the [Cayley construction](cayley-adaptive-gauge.md), and the mean-color hypothesis in [the harmonic generator bound](harmonic-adaptive-generator.md) were independently read. The source passes the audit below. A separate geometric check independently confirmed the equivariant first-jet extension and its endpoint restriction.

The result is a uniform directional Hilbert–Schmidt bound for the passive mean-color one-form at the explicit zero-spectator family and its color orbit. It is not a uniform estimate on an open neighborhood, a row or column sum bound for the full coefficient, or a physical thermal comparison.

The independent [finite-matrix diagnostic](check-summed-cayley-local-gauge.py), run with uv, passed eight cases at \(n=6,10\), \(R=2,5,20,100\), including forty orbit generators. It checks the actual frame, exact spectral values and physical support, the radial Fréchet derivative, and the orbit metric. Its scaled radial means are \(0.88422607,1.44859683,1.84622463,1.96588598\), identical at the two tested ranks. These checks supplement the all-parameter proof below; they do not test the abstract tubular extension or establish a uniform theorem by sampling.

## Algebra audit

Equations (1)–(5) use the actual Kato frame and the same coordinate-pullback convention as the earlier sources. Left multiplication of \(C\) by a unitary preserves \(C^*C\). Therefore the Gaussian remains unchanged globally, while the value \(u=1\) on the family preserves the entire static isometry there. The claimed directional norm is exactly the norm required in equation (6) of the harmonic-generator source: multiplication by \(i\) converts the skew mean to a Hermitian mean without changing its Hilbert–Schmidt norm.

Equations (6)–(8) have the stated stabilizer and metric normalization. An independent calculation of the positive adjoint Gram operator on the first four colors gives the following nonzero eigenvalues. Complex matrix-unit sectors are understood together with their adjoints; restriction to anti-Hermitian generators has the same positive spectrum.

| Sector | Eigenvalue |
| --- | --- |
| \(12,21\) | \(R^2+1,\ R^2+5\) |
| \(23,32\) | \(4R^2+1,\ 4R^2+5\) |
| \(13,31\) | \(9R^2+2\) |
| \(14,41\) | \(1\) |
| \(24,42\) | \(R^2+2\) |
| \(34,43\) | \(9R^2+1\) |
| Traceless diagonal subspace of colors \(1,2,3\) | \(2,\ 6\) |

For a cross entry from one of the first four colors to a bulk color of sign \(\varepsilon\), the eigenvalue is \((a_i-\varepsilon)^2+g_i\), with \(a=(R,0,-2R,R)\) and \(g=(1,2,1,0)\). This is at least one for \(R\ge2\). Between opposite bulk signs the eigenvalue is four; equal-sign bulk entries belong to the stabilizer. This proves the source's unit lower bound on the stabilizer complement without any rank loss. The high/low color gap is at least \(R-1\ge R/2\), and the radial velocity is orthogonal to the orbit tangent with squared norm six.

Equations (9)–(12) give the complete spectral decomposition needed for the estimate. Direct application of \(V\) gives \(Vu_j=-ie_{9,j}\), \(Vv_j=v_j\). Compression of the diagonal physical precision then gives the three displayed \(f_j\). All high spectral vectors have physical support in colors \(1,3,4\). The only high-color leakage from the low spectral subspace is the component of \(v_1\) of length \((R^2+1)^{-1/2}\) and that of \(v_3\) of length \((4R^2+1)^{-1/2}\). These orthogonal contributions give the operator norm bound \(R^{-1}\); they do not incur a Hilbert–Schmidt factor depending on the number of low modes.

Equations (13)–(15) have the correct gauge sign. Differentiating equivariance gives \(dV=X_{\rm amb}V-VX_{\rm in}\) and \(dC=[X_{\rm in},C]\). Substituting into the original definition of \(M_C\) cancels the two occurrences of \(CX_{\rm in}C^{-1}\), leaving \(X_{\rm in}-CT_XC^{-1}\). The physical high/low decomposition bounds the off-diagonal block of \(T_X\) by \(C\sqrt q\,\|\delta_Xa\|/R\). Its conjugation by \(C\) costs only \(C\sqrt R\), while equal-type blocks have bounded condition numbers. The Hilbert–Schmidt norm of the full ambient \(X\) repeated in nine spatial directions and \(q\) spectator copies is \(3\sqrt q\,\|X\|_{\rm HS}\). Finally, normalized flavor trace has norm \((8q)^{-1/2}\). These factors prove a rank-independent mean bound in the actual orbit tangent metric.

Equations (16)–(18) also pass a direct sign check. In a moving real orthonormal pair \(u,v\), with \(\dot u=k v\), the frame connection equals \(-W_R\), where \(W_R=\dot Z Z^*\). Writing \(C=Z\operatorname{diag}(c_\nu)Z^*\), its basis-rotation derivative is \([W_R,C]\). The combination \([W_R,C]C^{-1}+CW_RC^{-1}\) is exactly \(W_R\), so the amplified off-diagonal terms cancel. This proves equation (17), including the positive phase derivative \(2y/(b^2+y^2)\).

The two rotations in \(W_R\) connect distinct spatial flavors, hence its flavor trace is zero. There are only a fixed number of varying color-spatial eigenvalues, each repeated \(q\) times: the bulk spectrum is constant. High fourth roots have phase derivatives \(O(R^{-3/2})\); the two varying bounded eigenvalues give \(O(R^{-3})\). Normalized flavor trace removes the spectator multiplicity. Thus equation (18) is uniform in both ranks.

## Extension audit

Equations (19)–(21) describe compatible first jets on one embedded invariant submanifold, rather than unrelated choices at individual points. The orbit stabilizer is constant for \(R>1\), the invariant squared radius recovers \(R\), and the radial velocity is independent of the orbit tangent. Compactness of each group orbit supplies the embedding and a positive local tubular radius on every compact radial interval.

The radius can be chosen to be a smooth positive invariant function of \(R\), bounded above by one and small enough to remain inside the gapped set. A normal cutoff that vanishes before this radius is reached makes extension by the identity smooth at the normal boundary. The radial cutoff vanishes for \(R\le7/4\), before reaching the auxiliary endpoint \(3/2\). The cap on tube radius ensures that points over \(R\to\infty\) cannot accumulate at a finite ambient point. The resulting global unitary need not have compact support along the family.

At a point of the target family \(R\ge2\), the exponent in (20) vanishes. Differentiating it gives exactly \(-m_C(P_{\rm N}H)\); derivatives of its base point and cutoff multiply the zero normal coordinate and do not contribute. Its tangential derivative is therefore zero. Equivariance of \(m_C\), the invariant metric, and the normal projection gives equivariance of this single exponential map, including at nontrivial stabilizers. No integrability condition on curvature is required to prescribe these normal first derivatives.

The restriction \(R\ge2\) is material for this extension argument. An arbitrary smooth equivariant one-form need not admit the same jet prescription all the way down to \(R>1\) inside the full gapped domain: the stabilizer enlarges at \(R=1\), where color \(4\) joins the bulk \(+1\) eigenspace. The source avoids this compatibility issue by its auxiliary interval and radial cutoff.

Equations (22)–(23) follow from the exact pullback law \(M_{\widehat C}=dO\,O^*+OM_CO^*\), with \(O=1_8\otimes u\otimes1_q\). The normalized flavor trace of \(dO\,O^*\) is \(du\,u^*\), with no residual multiplicity. At the family, the resulting mean is \(m_C(P_{\rm T}H)\). Orthogonality of the orbit and radial components and their independent bounds prove (5) for every full Hermitian variation; restriction to the traceless subspace is valid.

## Scope audit

All twenty-three equations pass. The source's final limitations are necessary:

* The spectator is zero; the physical high/low leakage estimate used here fails in the stated expander construction.
* No positive radius of validity independent of rank or amplitude is proved.
* The directional mean bound does not by itself estimate the row and column sums of the complete coefficient or its exact vacuum trace.
* A globally smooth unitary and a pointwise first-jet estimate do not supply cutoff-energy bounds or an integrated kinetic estimate.
* No assertion about the full singlet Gibbs trace, the ordered limits, or the \(14/5\) coefficient follows from this construction alone.
