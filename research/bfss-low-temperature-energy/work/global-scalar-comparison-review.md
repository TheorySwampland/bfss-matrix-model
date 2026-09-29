# Global scalar comparison review

The complete [source](global-scalar-comparison-obstruction.md), [entry](../ENTRY.md), [problem](../input/problem.md), and [bounded-transverse source](bridge-trace-control.md) were read. All twenty-five displayed source equations pass this independent audit. The conclusions concern the two expressly defined comparison operators, not the spectrum or Gibbs state of BFSS.

## Form and trial

The exact spectral chart supplies the full positive angular square before its removal. The longitudinal fermion lower endpoint is exactly minus the zero point of the eight transverse root oscillators; the remaining complete-fermion norm is at most \(a_N|Y|\), with \(a_N^2=32N(N^2-1)\). Thus the comparison has the sign stated in source equation (3). Positive mass controls both remaining negative linear terms, establishes a semibounded Friedrichs realization, and gives finite heat trace by comparison with a massive scalar oscillator.

Write \(d=N^2-1\). At each frozen chamber point, the shifted transverse oscillator \(Q_D\) is nonnegative, including its free Cartan directions. Completing the transverse scalar square therefore gives the lower endpoint \(-16d/m^2\).

The normalized chamber trial is \(\Delta(\lambda)e^{-N|\lambda|^2/2}\). Its Vandermonde degree is \(N(N-1)/2\), and its chamber dimension is \(N-1\). Harmonicity of the Vandermonde gives total frequency-one ground energy \(d/2\). Scalar dilation or direct Gaussian integration then gives kinetic energy \(d/4\) and \(\langle|\lambda|^2\rangle=d/(2N)\). The collision-wall zero is essential: an unrestricted \((N-1)\)-dimensional Gaussian would give incorrect moments.

The eight transverse frequency-one Gaussians have kinetic energy \(2d\) and total fluctuation radius squared \(4d/N\). Their fixed diagonal displacement commutes with every chamber matrix. For each transverse matrix, the color identity

\[
\sum_a\|[D,t^a]\|_{\rm HS}^2=2N|\lambda|^2
\]

therefore gives mean mixed commutator norm squared \(|\lambda|^2\). The complete distinguished-direction quadratic potential has mean \(2d\). Combining both kinetic terms, this potential, and all fluctuation regulator terms gives precisely \((17+9m^2)d/4\). Jensen's inequality supplies \(\langle|Y|\rangle\ge t\); optimizing the diagonal displacement at \(t=a_N/(Nm^2)\) produces \(-16d/m^2\). Dropping \(-E_B(D)\) increases this trial upper bound and is legitimate.

The product trial belongs to the chamber Friedrichs form domain. Compact smooth approximation preserves all polynomial moments. Its energy and spectral Jensen imply the trace lower bound without any assumption about a BFSS state realizing this artificial energy.

## Trace upper bound

Reserving a fraction \(\delta\) of the transverse regulator gives the scalar allowance \(16d/((1-\delta)m^2)\). Each remaining real fiber coordinate has frequency \(\Omega=(\omega^2+\delta m^2)^{1/2}\), while the zero-point subtraction remains \(\omega/2\). Its exact partition function is

\[
\frac{e^{-\beta(\Omega-\omega)/2}}{1-e^{-\beta\Omega}}
\le(1-e^{-\beta\sqrt\delta\,m})^{-1}.
\]

There are \(8d\) such real coordinates. This count includes the \(8(N-1)\) transverse Cartan directions and gives no small-gap singularity at fixed positive mass.

Fixed transverse Hermite projections commute with the chamber derivatives. On compact chamber subsets, the positive quadratic fiber form is equivalent to an isotropic oscillator form, so their increasing finite-dimensional subspaces give the required form core. Fiber min–max bounds each compressed heat trace by the full fiber trace. The finite-bundle trace estimate, followed by compact chamber exhaustion and positive-trace lower semicontinuity, yields source equation (16). This is a complete scalar trace inequality; no operator-valued partial-trace ordering is assumed.

The exact chamber factor is \(e^{-\beta md/2}/\prod_{j=2}^N(1-e^{-j\beta m})\). Its upper bound by the unrestricted trace-zero oscillator suffices for uniformity in rank. Taking \(\delta=m^2\), using \((N-1)/N^2\le1/4\), and comparing with the trial lower bound proves

\[
\frac{m^2}{N^2}\log\operatorname{Tr}e^{-\beta L_{N,m}}
=16\beta(1-N^{-2})+O_\beta(m^2\log(1/m))
\]

uniformly for all \(N\ge2\). Both ordered rank pressure envelopes consequently have coefficient \(16\beta\); their existence as full rank limits is unnecessary.

## Exact fermion check

The matrix-valued variant retains every original fermion mode and the complete Yukawa operator. It still omits the transverse quartic and the entire nonnegative angular square. Its positive-mass domain and trace-class property follow from the same massive oscillator comparison with a linear matrix-valued norm bound.

For an ordered diagonal displacement \(h\), the balanced root ground state of \(F_2(h)\) has energy \(-8\sum_a v_a h_a\), with \(v_a=2a-N-1\). The identity \(\sum_a v_a^2=N(N^2-1)/3\) gives the exact numerical coefficient. Its spin covariance is proportional to \(\Gamma^2\), so the longitudinal mean vanishes by \(\operatorname{tr}_{16}(\Gamma^1\Gamma^2)=0\). All centered bosonic fluctuations contribute zero to the linear Yukawa expectation.

The same bosonic trial consequently has the previously checked \((17+9m^2)d/4\) cost plus \(Nm^2|h|^2/2-8v\cdot h\). The minimizer \(h=8v/(Nm^2)\) is traceless with strictly increasing entries and yields \(-32d/(3m^2)\). Spectral Jensen proves the displayed comparison-trace lower bound. The source correctly claims neither a matching coefficient for this variant nor any lower bound on the BFSS heat trace.

## Scope

An upper comparison whose own trace diverges gives no lower bound on the original trace. The source correctly preserves this direction and identifies the older logarithmic BFSS upper estimate as stronger globally. The scalar obstruction applies to the exact scalarization and removal of transverse quartic and angular terms. The matrix-valued variant shows that restoring only the fermion operator does not suffice. Neither excludes another use of the omitted bosonic terms or a compatible family of directional comparisons.

Local links, display delimiters, and whitespace were checked. No canonical file was modified by this audit.
