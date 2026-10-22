# SU(3) filtered radiation deficit

Date: 2026-10-23. Batch: 080. This note gives an energy-adapted positive trace test for the complete physical point spectrum in \([1/2,1]\). It removes the requirement that every high-energy direction of the old observation radiate almost completely in a low-energy window. The test is not evaluated here. Its finite energy and filter-time errors are numerical; the remaining required quantity is one explicit aggregate radiation residual.

The research [entry](../ENTRY.md) was read fully. The compact observation is the new [local physical spectral observation](su3-local-physical-spectral-observation.md). The [finite-window radiation obstruction](binary-finite-window-radiation-obstruction.md) shows why saturation of the unfiltered large Hermite quotient cannot pass. The accepted batch-079 capture is used through the new local observation; none of its constants or certificates is changed.

## Actual observation and rank envelope

Write \(H=H_3^{\rm phys}\), \(I=[1/2,1]\), and
\[
S=2^{6019}+2^{14}<2^{6020},\qquad
P=e_{B_S}\mathbf1_{[0,4]}(H_{B_S}^{\rm phys})r_{B_S},
\qquad \kappa_D=2^{-18035}.
\tag{1}
\]
The local observation theorem gives
\[
\|P\psi\|^2\ge\kappa_D\|\psi\|^2
\quad\text{for every }H\psi=E\psi,\ E\in I,
\qquad
\operatorname{rank}P\ge2^{108162}.
\tag{2}
\]
This is the full physical projection. No ordinary type, Clifford component, macro momentum, or child spectral subspace has been removed.

A generous upper rank bound will be useful for filter tails. Let \(r=\operatorname{rank}P\). On \(B_S\), the actual potential obeys \(V\ge0\) and \(V_F\ge-28S\). Compare the physical Dirichlet operator with the full seventy-two-dimensional Dirichlet Laplacian, with all \(2^{64}\) fermionic components. For any \(t>0\), heat trace domination by the free scalar kernel and the eigenvalue count give
\[
r\le2^{64}e^{(4+28S)t}(2S)^{72}(2\pi t)^{-36}.
\tag{3}
\]
The gauge restriction can only decrease this count. Choose \(t=(4+28S)^{-1}\), use \(e<4\), \(4+28S\le32S\), and \(S\ge1\). Then
\[
\boxed{\quad
r\le2^{318}S^{108}<2^{650478}<2^{651000}=:\overline r.
\quad}
\tag{4}
\]
No heat trace is computed numerically and no basis is allocated in obtaining (4).

The zero extensions in \(\operatorname{ran}P\) are global physical form vectors. They are generally not in \(D(H)\), much less in every \(D(H^k)\), because their normal derivatives need not match at the Dirichlet boundary. The global filter below is applied on \(L^2\) first; it supplies any later graph regularity.

## A filter that kills zero energy

Use the explicit function
\[
F(\lambda)=\lambda e^{-(\lambda-3/4)^2},\qquad \lambda\ge0,
\qquad A=F(H)P.
\tag{5}
\]
It satisfies
\[
F(0)=0,\qquad 0\le F(\lambda)\le1,
\qquad F(E)^2\ge\frac18\quad(E\in I).
\tag{6}
\]
Indeed, for \(\lambda>0\), \(\log\lambda\le\lambda-1\) gives the useful stronger envelope
\[
\log F(\lambda)
\le-(\lambda-5/4)^2.
\tag{7}
\]
On \(I\), \(F(E)^2\ge\frac14e^{-1/8}>\frac18\). The filter therefore removes every zero eigenvector exactly while preserving a stated fraction of the capture on the target band. It also suppresses high physical energy rather than high oscillator degree.

For every integer \(k\ge0\), \(\sup_{\lambda\ge0}\lambda^kF(\lambda)<\infty\). Thus
\[
F(H)P:\mathcal H_{\rm phys}\longrightarrow D(H^k)
\quad\text{is bounded for every fixed }k.
\tag{8}
\]
Equation (8), not the local Dirichlet realization, justifies any later use of the resulting columns as global Hamiltonian-graph or moment inputs. The operator remains finite rank, but its global output is not supported in \(B_S\).

## Positive aggregate test

Let \(P_{\rm rad}\) be any established orthogonal projection onto a subspace of the physical absolutely continuous spectral space. It need not be the whole absolutely continuous projection. Define
\[
\boxed{\quad
\mathcal D_P
=P F(H)(1-P_{\rm rad})F(H)P\ge0,
\qquad
\mathcal T_P=\operatorname{Tr}\mathcal D_P
=\|(1-P_{\rm rad})F(H)P\|_{\rm HS}^2.
\quad}
\tag{9}
\]
This formulation is independent of the orthonormal basis used for \(\operatorname{ran}P\). The equivalent matrix balance is
\[
\mathcal D_P=A^*A-A^*P_{\rm rad}A.
\tag{10}
\]
The target on the right of (10) is \(A^*A\), not the identity matrix on the unfiltered observation. A vector carrying negligible physical energy in the window need not have radiation Gram eigenvalue close to one.

If \(\{\psi_j\}_{j=1}^m\) is any orthonormal family of point eigenvectors with energies in \(I\), then \(P_{\rm rad}\psi_j=0\). Taking their contribution to the Hilbert--Schmidt norm gives
\[
\mathcal T_P
\ge\sum_{j=1}^m\|P F(H)\psi_j\|^2
\ge\frac{\kappa_D}{8}\,m.
\tag{11}
\]
No commutation of \(P\) with the global Hamiltonian or the physical charges is used. Equation (11) also holds if the known radiation space has not been proved complete. Uncovered absolutely continuous or singular continuous components can increase the left side and prevent the test from succeeding; they cannot invalidate an upper-bound certificate.

There is a useful exact multiplicity gain. On a positive energy eigenspace the sixteen normalized physical charges obey
\[
c_\alpha=Q_\alpha/\sqrt E,
\qquad \{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}.
\tag{12}
\]
The eight commuting involutions \(i c_{2j-1}c_{2j}\) have joint eigenspaces. Starting from any nonzero joint component, the appropriate eight Clifford creation or annihilation operators generate \(2^8\) mutually orthogonal vectors at the same energy. Equivalently this is the standard complex Clifford matrix algebra of size \(2^8\). Every nonzero positive eigenspace therefore contains at least 256 orthogonal states. All remain in the physical space; no selection of a preferred ordinary type is made.

Combining (11)--(12) gives the strict sufficient exclusion test
\[
\boxed{\quad
\mathcal T_P<32\kappa_D=2^{-18030}
\quad\Longrightarrow\quad
\sigma_{\rm pp}(H)\cap[1/2,1]=\varnothing.
\quad}
\tag{13}
\]
More generally, (11) bounds the total number of point states in the band by \(8\mathcal T_P/\kappa_D\). A supersymmetric graded trace cannot replace (9): positive-energy multiplets have cancelling graded multiplicities, whereas (9) is an ungraded positive quantity.

## Numerical energy-window tail

The filter permits a moderate radiation energy window. Suppose \(P_{\rm rad}\) is a known reducing radiation projection and put
\[
P_{\rm rad}^{\le K}=P_{\rm rad}\mathbf1_{[0,K]}(H),
\qquad K=2^{10}=1024.
\]
The deficit computed with this smaller projection is larger. Its excess is bounded without resolving any physical channel:
\[
\begin{aligned}
0\le\mathcal T_P^{\le K}-\mathcal T_P
&=\|P_{\rm rad}\mathbf1_{(K,\infty)}(H)F(H)P\|_{\rm HS}^2\\
&\le\overline r\sup_{\lambda>K}F(\lambda)^2\\
&\le2^{651000}e^{-2(K-5/4)^2}
<2^{-18040}.
\end{aligned}
\tag{14}
\]
For the last inequality, \(K-5/4>1022\), \(e>2\), and
\(2\cdot1022^2-651000=1437968>18040\).
Thus the part above energy 1024 is not a numerical obstacle for this filtered test. The interval includes the zero threshold, but the exact factor \(F(0)=0\) removes point mass at zero. No positive lower momentum cutoff is introduced.

## Numerical filter-time tail

Use the Fourier convention
\(\widehat F(s)=\int_{\mathbb R}F(\lambda)e^{-is\lambda}\,d\lambda\),
where the same formula (5) defines a Schwartz function on the full real line. Direct Gaussian integration gives
\[
\widehat F(s)=\sqrt\pi\,(3/4-is/2)e^{-s^2/4}e^{-3is/4},
\qquad
F(H)=\frac1{2\pi}\int_{\mathbb R}\widehat F(s)e^{isH}\,ds.
\tag{15}
\]
The negative real part of the scalar function is irrelevant because \(H\ge0\). The integral converges in operator norm.

Let \(F_T(H)\) be the integral restricted to \(|s|\le T\). For \(T\ge2\), the Gaussian tail gives
\[
\|F(H)-F_T(H)\|
\le\frac1{\sqrt\pi}\left(1+\frac{3}{2T}\right)e^{-T^2/4}
\le2e^{-T^2/4}=:\varepsilon_T.
\tag{16}
\]
For any orthogonal projection \(R\), finite rank of \(P\) gives
\[
\left|
\|(1-R)F(H)P\|_{\rm HS}^2
-\|(1-R)F_T(H)P\|_{\rm HS}^2
\right|
\le r(2+\varepsilon_T)\varepsilon_T.
\tag{17}
\]
Take
\[
T=2^{11}=2048.
\tag{18}
\]
Then \(\varepsilon_T<2^{1-1048576}\), and (4), (17) imply an error smaller than \(2^{-18040}\). The arithmetic retains the full rank bound; it does not assume that most source columns can be discarded.

The parameter \(s\) in (15) is Schrödinger time for \(e^{isH}\). There is no finite spatial propagation assertion for it. The separate wave time in the local observation proof multiplies \(\sqrt H\) and does have finite propagation. These are different estimates. Also, the sharply truncated \(F_T\) is used here only to control the bounded trace in (17); (8) is asserted for the full filter. A smooth compact time window would be needed if graph regularity of the approximation itself were required.

Consequently an actual certified evaluation of the finite-window, finite-filter-time quantity with upper bound
\[
\|(1-P_{\rm rad}^{\le1024})F_{2048}(H)P\|_{\rm HS}^2
+\varepsilon_{\rm eval}
<2^{-18030}-2^{-18039}
\tag{19}
\]
would pass the strict test. Here \(\varepsilon_{\rm eval}\) must bound the actual numerical or analytic evaluation error; it is not supplied by (14) or (17). The extra \(2^{-18039}\) pays both already evaluated tails conservatively.

## The remaining aggregate operator

Neither (14) nor (17) evaluates the residual in (19). The local observation has at least \(2^{108162}\) dimensions. Explicitly storing its basis, its Gram matrix, or one scalar per column is not an available implementation. Sampling a few Dirichlet modes or a few ordinary types has no proved capture property on the omitted point states.

A basis-free sufficient estimate can instead use an established radiation map \(\Omega:\mathcal H_{\rm ch}\to\mathcal H_{\rm phys}\) with isometric range inside \(P_{\rm rad}\), and a bounded coefficient map \(C\) from \(\operatorname{ran}P\) into its complete channel space. If \(\Omega_T\) is a finite-time approximation, then
\[
\|(1-P_{\rm rad})F(H)P\|_{\rm HS}
\le
\underbrace{\|F(H)P-\Omega_TC\|_{\rm HS}}_{\epsilon_{\rm fit}}
+
\underbrace{\|(\Omega_T-\Omega)C\|_{\rm HS}}_{\epsilon_{\rm Cook}}.
\tag{20}
\]
Thus \(\epsilon_{\rm fit}+\epsilon_{\rm Cook}<2^{-9015}\) would imply (13). Both are errors on the complete observation; neither is a norm on selected test columns. The finite-time image of \(\Omega_T\) is not assumed to lie in the radiation space. That is why the second term is necessary.

The presently admitted fixed-tube radiation family does not provide (20) on this complete observation. In particular, its ordinary cone columns have not been assembled into a global Hamiltonian intertwining bound for every child state and every macro velocity. The local charge-current source estimates do not by themselves give such a Hamiltonian Cook estimate. Applying a charge a second time would require a new graph bound on its residual.

## A new packet estimate and its exact premise

One quantitative estimate needed for a possible Cook implementation can nevertheless be evaluated independently. Let \(H_c\ge0\) be any complete child Hamiltonian, and put
\(K=H_c-\Delta_y/2\) on \(\mathcal H_c\otimes L^2(\mathbb R^9)\).
For a normalized macro Gaussian
\[
g_\sigma(y)=(\pi\sigma^2)^{-9/4}e^{-|y|^2/(2\sigma^2)},
\qquad g_{\sigma,t}=e^{it\Delta_y/2}g_\sigma,
\]
exact radial integration gives
\[
\begin{aligned}
\||y|^{-5/2}g_{\sigma,t}\|
&=c_9\sigma^{5/2}(\sigma^4+t^2)^{-5/4},\\
\||y|^{-5/2}\nabla_y g_{\sigma,t}\|
&=\sqrt2c_9\sigma^{3/2}(\sigma^4+t^2)^{-5/4},\\
c_9^2&=\frac{\Gamma(2)}{\Gamma(9/2)}
=\frac{16}{105\sqrt\pi}.
\end{aligned}
\tag{21}
\]
The origin is integrable in dimension nine. No positive macro-momentum cutoff occurs in (21).

Suppose an actual bounded channel map \(J\) has a Hamiltonian defect \(D=HJ-JK\) satisfying, on full child graph vectors and product macro tests, the genuinely additional estimate
\[
\|D(u\otimes v)\|
\le C_D\left(
\|(1+H_c)^{1/2}u\|\,\||y|^{-5/2}v\|
+\|u\|\,\||y|^{-5/2}\nabla v\|
\right).
\tag{22}
\]
Then the complete child graph is constant under \(e^{-itH_c}\), and (21) yields the explicit Cook tail
\[
\boxed{\displaystyle
\int_T^\infty\|De^{-itK}(u\otimes g_\sigma)\|\,dt
\le\frac{2c_9C_D}{3}T^{-3/2}
\left(
\sigma^{5/2}\|(1+H_c)^{1/2}u\|
+\sqrt2\sigma^{3/2}\|u\|
\right).}
\tag{23}
\]
This is valid without a child spectral projection. It is a new estimate for the full free macro continuum, conditional on the explicitly identified actual-Hamiltonian defect (22).

Equation (22) is not currently available for the actual complete rank-three channel map. A single unmatched geometric cone factor already produces a charge principal term of order \(|y|^{-1}\) on its transition. Its norm cannot be replaced by \(|y|^{-5/2}\) on arbitrary complete child data. A globally valid map must cancel or dynamically control that term, retain the complement, and prove the Hamiltonian residual bound. The fixed local charge lift does not supply these three facts merely by being compactly supported.

Even if (22) were established with a moderate constant, the displayed \(T^{-3/2}\) certificate would be sufficient for the tolerance in (20) only at times of order \(2^{6010}\) when the other factors are of order one. This is a limit of that error bound, not a lower bound on every possible scattering computation. The moderate filter time in (18) must not be confused with this potentially very long wave-operator convergence time.

## Outcome and next estimate

The new strict test is (13), with the zero-energy contribution removed, the entire physical target band captured, and both the high-energy radiation window and full-H filter truncation explicitly controlled. No test value below its threshold has been produced.

Two mathematically concrete tasks remain. First, a complete radiation approximation must give the two aggregate bounds in (20), or an equally strong direct bound on (9); the currently selected contact sector does not cover that operator. Second, the huge spatial capture radius creates at least \(2^{108162}\) low-energy local continuum modes. Removing those modes from an observation requires a proved point-state capture or radiation approximation, not just a change of basis. The wave-locality filter establishes a substantial improvement over the IMS recipe but does not solve this geometric problem.

A smaller-radius point-state concentration inequality, or a complete-channel residual estimate with a much stronger aggregate error bound than (23), is therefore a concrete independent target. The fixed-band test itself is only a milestone for the original question about unbounded positive point spectrum; it contains no statement about arbitrarily large energy or growing matrix rank.
