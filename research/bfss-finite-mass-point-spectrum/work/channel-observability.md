# Channel observability and zero radiation

Status: exact comparison-model result and a precise obstruction to one proposed BFSS exclusion argument. Written 2026-10-12. This note does not prove either answer to #70.

## Proposed exclusion mechanism

At a regular scalar-block configuration, the BFSS transverse supersymmetric oscillator has an even one-dimensional fast vacuum. One possible negative route would try to prove that this vacuum, together with arbitrary slow profiles and slow fermion polarizations, is cyclic under the full Hamiltonian. Such a statement would exclude an invariant subspace invisible to the entire vacuum observation.

It would not by itself exclude embedded eigenstates. The missing distinction is between vanishing vacuum projection and vanishing radiation of that projection. The following explicit differential operator has polynomial coupling, a cyclic open observation, and an exact embedded eigenstate with zero radiative source. Thus even complete algebraic observability needs a separate on-shell injectivity theorem before it can decide the BFSS question.

## Exact polynomial model

On \(L^2(\mathbb R;\mathbb C^2)\), take the self-adjoint operator associated with the nonnegative closed form of

\[
 H=-\frac{d^2}{dx^2}\mathbf1+
 \begin{pmatrix}3&x\\x&x^2\end{pmatrix}.
 \tag{1}
\]

The potential is nonnegative because

\[
 3|u|^2+2x\operatorname{Re}(\bar u v)+x^2|v|^2
 =2|u|^2+|u+xv|^2.
 \tag{2}
\]

Let \(f(x)=e^{-x^2/2}\). Direct differentiation gives

\[
 -f''=(1-x^2)f,
 \qquad
 \left(-\frac{d^2}{dx^2}+x^2\right)(xf)=3xf.
\]

Therefore

\[
 \boxed{\qquad
 H\binom f{xf}=4\binom f{xf}.
 \qquad}
 \tag{3}
\]

The vector is in the operator domain and is square integrable. Its squared norm is \(3\sqrt\pi/2\).

The eigenvalue is embedded. The smaller eigenvalue of the potential matrix is

\[
 v_-(x)=\frac{x^2+3-\sqrt{x^4-2x^2+9}}2\longrightarrow2,
 \tag{4}
\]

and the larger tends to infinity. For every \(\delta>0\), outside a compact set the potential is bounded below by \((2-\delta)\mathbf1\). Neumann bracketing and local compactness therefore give \(\inf\sigma_{\rm ess}(H)\ge2\). Conversely, choose a normalized eigenvector \(e_-(x)\) for \(v_-(x)\) on a positive exterior half-line. It can be chosen smoothly with \(e_-'(x)=O(x^{-2})\) and \(e_-''(x)=O(x^{-3})\). Multiplying it by plane-wave packets supported at \(x=L\), of width \(L^{1/2}\) and momentum \(k\), gives a Weyl sequence at \(2+k^2\). The derivative errors and \(v_-(x)-2\) tend to zero on those supports. Hence

\[
 \boxed{\sigma_{\rm ess}(H)=[2,\infty),\qquad 4\in\sigma_{\rm p}(H).}
 \tag{5}
\]

This model has a positive continuum threshold. It is not presented as a BFSS approximation or as a zero-threshold counterexample. Its role is the narrower logical test: cyclic observation and a nonzero polynomial coupling do not force every embedded eigenstate to radiate.

## Open observation is cyclic

Let \(P\) project onto the first component. The observation space

\[
 \mathcal O=\{(g,0):g\in L^2(\mathbb R)\}
\]

is cyclic for \(H\): the smallest closed reducing subspace containing \(\mathcal O\) is the full two-component Hilbert space.

Here is a direct argument. Let \(\mathcal K\) be a closed reducing subspace containing \(\mathcal O\). For \(g\in C_c^\infty(\mathbb R)\), both \((g,0)\) and

\[
 H(g,0)=(-g''+3g,xg)
\]

belong to \(\mathcal K\). Subtracting the first component shows that \((0,xg)\in\mathcal K\). The set of \(xg\), with \(g\in C_c^\infty\), is dense in \(L^2\): functions supported away from the single point \(x=0\) already form a dense subspace and can be divided by \(x\). Thus \(\mathcal K\) contains both components and equals the full space.

The same conclusion holds after restricting to either eigenspace of the combined reflection \((u,v)(x)\mapsto(u(-x),-v(-x))\). In the sector of the eigenvector (3), the observation includes all even first-component functions; multiplication by \(x\) densely reaches the odd second component. Both parity sectors have the open continuum. The example is therefore not explained by a symmetry sector absent from the open observation.

Equivalently, there is no nonzero reducing subspace with \(P\psi=0\). Nevertheless, the eigenstate in (3) has a nonzero first component on every exterior interval.

## Its radiative source vanishes exactly

Use the literal block decomposition of (1):

\[
 H_o=-\frac{d^2}{dx^2}+3,\qquad
 H_c=-\frac{d^2}{dx^2}+x^2,\qquad V=x.
\]

The first component of the eigenvalue equation at \(E=4\) reads

\[
 (H_o-4)f=-x^2f.
 \tag{6}
\]

The Fourier transform of the source is

\[
 \widehat{x^2f}(k)=(1-k^2)\widehat f(k).
 \tag{7}
\]

The open-channel energy shell is \(k^2+3=4\), so the source vanishes exactly at both shell points \(k=\pm1\). The inverse image in (6) is the actual square-integrable function \(f\), not an outgoing nonnormalizable solution. The second component of the eigenvalue equation is satisfied simultaneously by (3).

Thus this is an exact zero-width state with genuinely nonzero polynomial off-diagonal coupling. There is no pointwise decoupling: \(V(x)\ne0\) almost everywhere, and \(V(x)xf=x^2f\) is nonzero. The cancellation concerns the on-shell Fourier transform.

This answers a stronger logical test than the fact that arbitrary sources can belong to \(\operatorname{Ran}(H_o-E)\). Here the source is generated by the closed component of a genuine eigenvector of the full coupled differential operator, while the open observation remains cyclic.

## What cyclicity would prove for BFSS

Write \(P(c)\) for the fast-vacuum projection in a scalar-block chart and let the observation space contain \(P(c)\)-valued smooth slow profiles. If this observation were cyclic under the exact Hamiltonian, then an eigenstate whose whole observed function vanished,

\[
 P(c)\Psi(c,\cdot)=0
\]

on every relevant exterior chart could be excluded, provided cyclicity were proved for that exterior observation space and the actual domain. The argument is that an eigenvector orthogonal to the observation is orthogonal to its entire spectral orbit.

An \(L^2\) eigenstate at positive energy instead supplies a zero-radiation condition. In a justified Feshbach representation this has the form

\[
 \delta(H_o-E)^{1/2}V\Psi_c=0.
 \tag{8}
\]

Neither (8) nor elliptic unique continuation implies the displayed vanishing of \(P\Psi\). Elliptic unique continuation concerns vanishing of the full function on an open configuration-space set; the vacuum projection integrates transverse variables, and zero radiation concerns a further restriction to the energy shell. The polynomial model explicitly separates all three notions.

A useful negative theorem would need to establish injectivity of the on-shell observation on the actual solution space of the real Feshbach equation, not merely cyclicity of \(P\) or nonvanishing of individual interaction coefficients. Schematically, for every positive target energy it must exclude nonzero simultaneous solutions of

\[
 \begin{aligned}
 &\bigl[H_c-E-V^*(H_o-E-i0)^{-1}V\bigr]u=0,\\
 &\delta(H_o-E)^{1/2}Vu=0,
 \end{aligned}
 \tag{9}
\]

and must also handle states outside the chosen core decomposition. This restates the [extraction interface](eigenstate-extraction.md) with a concrete counterexample to replacing its second line by algebraic coupling or channel cyclicity.

## Local algebra remains useful within that limit

A finite-dimensional oscillator calculation could still identify an exact reducing structure or remove a proposed selection rule. Its scope must be specified. The operator algebra of a frozen normal Hamiltonian differs from the algebra generated by the full Hamiltonian and all slow multiplication operators; differentiating with respect to center variables adds operators that the frozen problem does not contain. Conversely, cyclicity for a larger algebra with artificial independent control of coefficients does not imply cyclicity for the actual BFSS Hamiltonian.

For example, at a fixed scalar configuration whose center differences span \(s\) spatial directions, the frozen problem retains a \(\operatorname{Spin}(9-s)\) stabilizer. The fast vacuum is a stabilizer singlet. Tensoring it with all slow fermion polarizations gives only finitely many stabilizer types, while the gauge-neutral normal oscillator space contains arbitrarily large stabilizer types whenever \(9-s\ge2\). Thus a claim that the frozen vacuum is cyclic on the entire fast Fock space is already false in that setting. Slow-coordinate dependence or restriction to specified stabilizer types changes the question. At sufficiently large rank a generic center configuration spans all nine spatial directions, so this particular obstruction disappears; it gives no all-rank exclusion or protection.

The separate [root-algebra calculation](channel-root-algebra.md) makes this distinction explicit in the smallest triangle. At noncollinear \(SU(3)\) centers it gives a cubic \(4\operatorname{Re}(uv\bar w)\) with a nonzero vacuum-to-neutral-three-boson matrix element, and shows that its surviving root signs are precisely Cartan gauge. It also gives explicit high stabilizer-weight vectors invisible to every word of the frozen invariant algebra whenever the center span has dimension at most seven. Thus a proposed root-parity protection fails generically, while whole-fiber frozen cyclicity also fails in that range. These are different statements.

The exact comparison (1)–(9) remains relevant even if an enlarged BFSS algebra is eventually proved irreducible: irreducibility would leave the on-shell cancellation problem intact.
