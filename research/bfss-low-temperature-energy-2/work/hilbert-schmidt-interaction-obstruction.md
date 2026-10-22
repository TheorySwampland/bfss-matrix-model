# Hilbert Schmidt interaction bound and rank spike obstruction

The internal fast-fermion perturbation admits a relative excitation bound using a weighted Hilbert–Schmidt radius, with no internal operator-norm cutoff. The same replacement fails for the complete bosonic interaction comparison if the exact internal Hamiltonian is retained. A rank-four construction inside two macroscopic blocks has vanishing normalized internal Hilbert–Schmidt radius, yet off-block coordinates cancel an order-\(N^2\) internal quartic potential.

The bosonic obstruction is proved with coherent oscillator states on the frozen fast fiber. It rules out the corresponding general fiber form inequality. Those coherent states are not asserted to be physical singlets or actual BFSS Gibbs states; a physical-state or Gibbs-specific estimate could use further information. The construction also identifies why an approximation in normalized Hilbert–Schmidt distance does not by itself control the change of quartic energy.

## Fermion estimate without an operator norm

Let the reference fast excitation operator be

\[
K_f=\sum_j\omega_j f_j^\dagger f_j,
\qquad \omega_j\ge R>0.
\]

Consider a Hermitian quadratic perturbation whose expectation in the reference filled-band vacuum is zero. In particle–hole excitation variables it has the form

\[
V_F=f^\dagger h f
+\frac12\left(f^\dagger\Delta f^\dagger+\text{adjoint}\right),
\qquad h=h^\dagger,\quad\Delta^{\mathsf T}=-\Delta.
\tag{1}
\]

For any \(\delta>0\), the scalar inequality \(\pm u\le\delta R+u^2/(4\delta R)\) gives

\[
\begin{aligned}
\mathord\pm f^\dagger h f
&\le\delta R\sum_j f_j^\dagger f_j
+\frac1{4\delta R}f^\dagger h^2f\\
&\le\delta K_f+\frac{\operatorname{Tr}h^2}{4\delta R}.
\end{aligned}
\tag{2}
\]

The second step uses \(0\le f^\dagger h^2f\le\operatorname{Tr}h^2\), which is specific to fermions. For the pair term put \(B_i=\tfrac12\sum_j\Delta_{ij}f_j^\dagger\) and complete the annihilation squares. The CAR imply

\[
\mathord\pm\frac12
\left(f^\dagger\Delta f^\dagger+\text{adjoint}\right)
\le\delta K_f+\frac{\|\Delta\|_{\mathrm{HS}}^2}{4\delta R}.
\tag{3}
\]

Taking \(\delta=\varepsilon/2\) proves

\[
\boxed{
\mathord\pm V_F
\le\varepsilon K_f
+\frac{\operatorname{Tr}h^2+\|\Delta\|_{\mathrm{HS}}^2}
{2\varepsilon R}.
}
\tag{4}
\]

There is no condition on \(\|h\|/R\). This improves the number-conserving part of the earlier [quadratic fermion comparison](spectral-block-interaction-comparison.md#quadratic-fermion-lemma) when internal operator norms are large but their squared trace is controlled.

## Weighted internal radius

For block ranks \(n_p\), let \(A_{p,I}\) be traceless internal Hermitian matrices. On the rectangle \(E_{pq}\), the original one-particle perturbation is

\[
\mathsf H_{A,pq}=\sum_{I=1}^9\Gamma^I\otimes
\left(L_{A_{p,I}}-R_{A_{q,I}}\right).
\tag{5}
\]

The filled-band scalar vanishes by block tracelessness, as in the existing rectangle calculation. The particle–hole decomposition of a Hermitian matrix preserves the identity

\[
\operatorname{Tr}h^2+\|\Delta\|_{\mathrm{HS}}^2
=\operatorname{Tr}\mathsf H_A^2.
\tag{6}
\]

Indeed, in positive/negative-band blocks the left side is
\(\operatorname{Tr}\mathsf H_{++}^2+\operatorname{Tr}\mathsf H_{--}^2+2\|\mathsf H_{+-}\|_{\mathrm{HS}}^2\).
Gamma orthogonality and block tracelessness give

\[
\begin{aligned}
\sum_{p<q}\operatorname{Tr}\mathsf H_{A,pq}^2
&=16\sum_{p<q}\sum_I
\left[n_q\operatorname{Tr}A_{p,I}^2+n_p\operatorname{Tr}A_{q,I}^2\right]\\
&=16\sum_p(N-n_p)\sum_I\operatorname{Tr}A_{p,I}^2.
\end{aligned}
\tag{7}
\]

Consequently the fast internal-background Yukawa term obeys

\[
\boxed{
\mathord\pm F_{A,\mathrm{cross}}
\le\varepsilon K_f
+\frac8{\varepsilon R}
\sum_p(N-n_p)\sum_I\operatorname{Tr}A_{p,I}^2.
}
\tag{8}
\]

Define

\[
a_{\mathrm{HS}}^2=\frac1N\sum_{p,I}\operatorname{Tr}A_{p,I}^2.
\]

The remainder in (8), divided by \(N^2\), is at most \(8a_{\mathrm{HS}}^2/(\varepsilon R)\). The exact weighted expression can be smaller when one block contains most of the rank. This estimate holds for arbitrary fast/slow correlations because it is an operator inequality, and needs no Gaussian assumption about the interacting state.

## Two block rank spike

Let \(N=2n\ge4\) and split the colors into two blocks of equal rank. Take

\[
C_1=\frac R2\operatorname{diag}(I_n,-I_n),
\qquad C_I=0\quad(I>1).
\tag{9}
\]

The actual longitudinal gap is exactly \(R\). Choose two active colors inside each block. On this four-dimensional active space, let \(\tau_i\) act on the block label and \(\sigma_i\) on the two active colors, with the usual Pauli matrices. All the following matrices vanish outside that space:

\[
\begin{aligned}
A_2&=\frac t2\tau_z\otimes\sigma_x,&
A_3&=\frac t2I\otimes\sigma_y,\\
Y_2^*&=\frac t2\tau_x\otimes I,&
Y_3^*&=-\frac t2\tau_y\otimes\sigma_z.
\end{aligned}
\tag{10}
\]

The \(A_I\) are block diagonal and traceless in each block, and the \(Y_I^*\) are strictly off block. Set all other internal and off-block means to zero. Direct Pauli multiplication gives

\[
[A_2,A_3]=\frac{it^2}{2}\tau_z\otimes\sigma_z
=-[Y_2^*,Y_3^*],
\qquad
[A_2,Y_3^*]=[Y_2^*,A_3]=0.
\tag{11}
\]

Hence the two full transverse matrices \(Z_2=A_2+Y_2^*\) and \(Z_3=A_3+Y_3^*\) commute. Nevertheless,

\[
\sum_I\operatorname{Tr}A_I^2=2t^2,
\qquad
V_{\mathrm{internal}}=\frac N2t^4.
\tag{12}
\]

At this configuration the complete transverse interaction exactly cancels that internal potential. Its longitudinal potential is only

\[
V_{\mathrm{long}}=NR^2t^2.
\tag{13}
\]

Choose \(t=N^{1/4}\). Then

\[
a_{\mathrm{HS}}^2=\frac2{\sqrt N}\longrightarrow0,
\qquad
\frac{V_{\mathrm{internal}}}{N^2}=\frac12,
\qquad
\frac{V(X)}{N^2}=\frac{R^2}{\sqrt N}\longrightarrow0.
\tag{14}
\]

The normalized squared radius at the mean configuration is

\[
w(X)=\frac{\sum_I\operatorname{Tr}X_I^2}{2N}
=\frac{R^2}{8}+\frac2{\sqrt N}.
\tag{15}
\]

Thus the small normalized Hilbert–Schmidt radius and small actual commutator potential do not control the quartic energy change caused by removing these off-block coordinates. The large internal operator norm \(t/2\) is the missing information in this example.

## Coherent state form obstruction

The preceding configuration also yields a form obstruction on the frozen fast Hilbert space. Keep \(C,A\) fixed as slow parameters and take all eight complex fast bosons per cross-color root with frequency

\[
\Omega=\sqrt{R^2+s}.
\]

Let the fast bosonic state be the normalized Gaussian coherent state with coordinate mean \(Y^*\), zero momentum mean, and vacuum covariance. Its fast excitation energy is exactly

\[
\langle K_b\rangle=N\Omega^2t^2.
\tag{16}
\]

Write \(Y=Y^*+\xi\). For each transverse direction, the real coordinate covariance of \(\xi\) is \((2N\Omega)^{-1}\) on the off-block subspace. For any fixed traceless Hermitian \(Z\), the adjoint Casimir gives

\[
\mathbb E\|[Z,\xi_I]\|_{\mathrm{HS}}^2
\le\frac{\operatorname{Tr}Z^2}{\Omega}.
\tag{17}
\]

Restriction from the full traceless Hermitian Gaussian to the off-block coordinates only decreases this positive quadratic expectation. Since \([Z_2,Z_3]=0\) and \(\sum_I\operatorname{Tr}Z_I^2=4t^2\), the Gaussian expansion of the full transverse potential has no constant term and no mean cubic term. Its quadratic expectation is at most \(14Nt^2/\Omega\). The [two-block Gaussian quartic formula](macroblock-vacuum-interaction.md#cross-block-quartic-cost) gives the remaining term \(7N^2/(4\Omega^2)\). Thus

\[
\boxed{
\langle V_\perp(C+A+Y)\rangle
\le\frac{14Nt^2}{\Omega}+\frac{7N^2}{4\Omega^2}.
}
\tag{18}
\]

Tensor this state with the filled background fast-fermion vacuum and any even internal fermion density. The internal-background fast Yukawa expectation vanishes by block tracelessness. The coordinate-dependent Yukawa term has zero expectation: in two blocks it contains one fast and one slow fermion, and the fast vacuum has zero odd moment. The reference fast fermion excitation is zero.

Let \(H_{\mathrm{slow}}\) retain the exact internal potential and internal Yukawa operator, the slow scalar regulator, and the original positive fast regulator scalar. In the frozen Hamiltonian, those identical slow terms cancel when forming
\(H_{\mathrm{frozen}}-H_{\mathrm{slow}}-(1-\epsilon)K\).
For every fixed \(0<\epsilon<1\), (12), (16), and (18) imply

\[
\frac1{N^2}
\left\langle H_{\mathrm{frozen}}-H_{\mathrm{slow}}-(1-\epsilon)K\right\rangle
\le
\frac{\epsilon\Omega^2t^2}{N}
-\frac{t^4}{2N}
+\frac{14t^2}{N\Omega}
+\frac7{4\Omega^2}.
\tag{19}
\]

Taking \(t=N^{1/4}\) proves

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\left\langle H_{\mathrm{frozen}}-H_{\mathrm{slow}}-(1-\epsilon)K\right\rangle
\le-\frac12+\frac7{4\Omega^2}.
}
\tag{20}
\]

In particular, no rank-uniform general frozen-fiber lower bound can have the form

\[
H_{\mathrm{frozen}}\ge H_{\mathrm{slow}}+(1-\epsilon)K-D,
\qquad
\frac D{N^2}\le C_\epsilon
\left(\frac{a_{\mathrm{HS}}^2}{R}+\frac1{R^2}\right),
\tag{21}
\]

with \(C_\epsilon\) independent of \(N,R\). First take rank to infinity, then choose \(R\) large enough that the right side of (20) remains negative beyond the proposed \(C_\epsilon/R^2\) allowance. The exact longitudinal gap stays \(R\) throughout.

The coherent state has \(\langle w\rangle\to R^2/8+1/\Omega\) and a bounded second radius moment at each fixed \(R,s\). Its actual quartic expectation includes the longitudinal vacuum contribution \(N^2R^2/\Omega\); unlike the mean configuration in (14), it does not have vanishing \(\langle v\rangle\) as rank grows. Nevertheless its limiting relative commutator scale is \(\langle v\rangle/\langle w\rangle^2=O(R^{-3})\) as \(R\to\infty\). Small relative noncommutativity alone therefore does not repair the frozen internal-energy comparison.

## Remaining physical question

Equations (19)–(21) concern the complete multiplication and fast-kinetic operator on a frozen fiber. They contain no slow derivatives or exact orbit kinetic form, and the displaced coherent state is not residual-block invariant. A physical-singlet counterexample would require a controlled equivariant slow packet and its orbit energy; that construction is not supplied here.

Accordingly this result rules out a uniform Hilbert–Schmidt replacement in the general fiber form lemma. It does not rule out a weaker comparison averaged in the actual physical Gibbs state, a source-weighted treatment of low-rank spikes, or a reset that retains the spike directions as additional slow variables. Such a result must use information beyond the normalized internal radius and an unweighted almost-commuting approximation. The fermion estimate (8) remains valid independently of that bosonic obstruction.
