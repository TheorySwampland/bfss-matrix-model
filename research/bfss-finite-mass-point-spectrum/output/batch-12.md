# Twelfth research batch

Date: 2026-10-12. Status: **PROGRESS; Physics Atlas #70 remains unresolved.** No increasing-rank sequence of exact positive eigenvalues has been constructed, and no uniform massive-window exclusion has been proved. The full entry was reread on continuation. The results below have complete derivations in the linked work notes and have not received a separate independent review.

This batch supplies four complementary results: an actual 450-dimensional core trial space; an exact global self-adjoint reduction with the core retained; a smooth common fast band and sixteen simultaneous physical equations; and a distinction between harmless free internal energy and genuine descendant thresholds. Their limitations identify the next dynamical information needed.

## Core trial

Let $\Omega_N$ be the accepted physical singlet zero state, $G_{ij}=\operatorname{Tr}(X_iX_j)$, $A=G-r^2I_9/9$, and $s=\operatorname{Tr}A^2$. The rank-four harmonic tensor

$$
F=\operatorname{STF}_4\operatorname{Sym}(A\otimes A)
$$

has 450 components. For any nonzero compact radial cutoff $\chi$ in $B_R$, the vectors $\chi F_a\Omega_N$ are 450 independent physical Dirichlet form vectors, all orthogonal to $\Omega_N$. Spin(9) invariance makes their entire complex span have one common Rayleigh quotient. The exact real-multiplier identity and Schur's lemma give

$$
\lambda_{450}^D(R)\le\mathcal R_4(\chi)
=\frac{\tfrac12\int\sum_a|\nabla(\chi F_a)|^2\,d\mu_N}
{\int\chi^2\|F\|^2\,d\mu_N},
\qquad d\mu_N=\|\Omega_N\|^2dX.
$$

This does not set the complex ground-state current to zero. All moments are compactly truncated. In particular no eighth global ground-state moment is required.

For a nonnegative nonincreasing cutoff, set

$$
M_\chi=\int\chi^2s^2d\mu_N,\qquad
D_\chi=\int\chi^2r^2s\,d\mu_N,\qquad
B_\chi=\int(\chi')^2s^2d\mu_N.
$$

The exact tensor norm and derivative calculation yield

$$
\boxed{\quad
\lambda_{256}^D(R)\le\lambda_{450}^D(R)
\le\frac{50336}{441}\frac{D_\chi}{M_\chi}
+\frac{143}{98}\frac{B_\chi}{M_\chi}.
\quad}
$$

At $R=Cs_N\asymp N^{5/6}$, define

$$
\eta_N^2=\frac{M_\chi}{R^2D_\chi},\qquad
\beta_N=\frac{R^2B_\chi}{M_\chi}.
$$

The sufficient condition $\eta_N^{-2}+\beta_N=O(N^{2/3})$ gives energy $O(N^{-1})$; a little-oh version gives vanishing mass. Thus an effective relative anisotropy of order $N^{-1/3}$ can suffice if the weighted boundary cost is controlled. Neither ratio is currently bounded uniformly for the actual ground state. Radius information alone is insufficient: for $N\ge4$, nine Hilbert--Schmidt orthonormal traceless matrices give a noncommuting tuple with $G=r^2I_9/9$ and $A=0$.

For the separate proper-block construction, a compactly cut internal zero state has energy at most

$$
\frac{t_n}{2(C-c)^2s_n^2p_n},
$$

where $p_n$ is its probability in $r\le cs_n$ and $t_n$ its cutoff-shell probability. A lower quantile $p_n\gtrsim N^{-2/3}$ would suffice for the internal $O(N^{-1})$ cost when $n=N-1$. That quantile and the full physical transverse lifting cost remain unproved.

These are trial-space upper bounds, not positive spectral atoms or a lower bound for the 256th level. They give a concrete test of whether the proposed natural-core count can hold. Full derivation: [Physical ground-state trial](../work/core-trial.md).

## Global self-adjoint reduction

Let $T$ be the first-root analysis map, including the physical chart cutoff, fixed fast gate, exact slice, and selected fast row. Choose $\rho_0^2+\rho_1^2=1$, with $\rho_1=0$ on $r\le R$ and $\rho_1=1$ on $r\ge2R$, and define

$$
F_Ru=(\rho_0u,T\rho_1u).
$$

The core is an actual retained component. The map is a contraction into the physical core plus physical slow coefficient space $\mathcal K$. The new estimate holds for **every physical form vector**:

$$
\|u\|^2-\|F_Ru\|_{\mathcal K}^2
\le a_{N,R}q_N[u]+b_{N,R}\|u\|^2,
$$

where

$$
a_{N,R}=\frac{CN^{9/2}}R,\qquad
b_{N,R}=C\left(\frac{N^{9/2}}R+
\frac{N^{10}}{R^2}+\frac{N^{57/2}}{R^3}\right),
\qquad R\ge C_0N^{19/2}.
$$

The proof combines radial and angular IMS, the measured off-block gate, and the all-charge tube coercivity. No eigenstate equation or positive exterior norm is used. For sufficiently large $C_0$, $b\le1/4$ and the invisible form space $D(q_N)\cap\ker F_R$ has gap

$$
g_{N,R}=(1-b)/a\ge cR/N^{9/2}.
$$

Give $\mathcal E=\operatorname{ran}F_R$ the minimal-preimage norm

$$
\|\eta\|_{\mathcal E}
=\inf_{F_Ru=\eta}\|u\|
=\|(F_RF_R^*)^{-1/2}\eta\|_{\mathcal K}.
$$

This makes $\mathcal E$ a complete quotient Hilbert space, with dense form domain $\mathcal D=F_R D(q_N)$. For $0\le\varepsilon<g_{N,R}$, minimizing $q_N[u]-\varepsilon\|u\|^2$ on the fiber $F_Ru=\eta$ gives a unique variational lift $Z_\varepsilon\eta$. Its form

$$
s_\varepsilon[\xi,\eta]
=(q_N-\varepsilon)[Z_\varepsilon\xi,Z_\varepsilon\eta]
$$

is closed and semibounded on the fixed domain $\mathcal D$. The associated operator $S_\varepsilon$ is self-adjoint, and

$$
\boxed{\quad
F_R:\ker(H_N-\varepsilon)\simeq\ker S_\varepsilon,
\qquad F_R^{-1}=Z_\varepsilon\text{ on these kernels}.
\quad}
$$

The converse uses the original closed physical form, so a lifted kernel vector belongs to the original operator domain and is an actual eigenvector. The exact physical form-dual source becomes $f[Z_\varepsilon\xi]$, and

$$
\partial_\varepsilon s_\varepsilon[\xi,\eta]
=-\langle Z_\varepsilon\xi,Z_\varepsilon\eta\rangle.
$$

This establishes symmetry without asserting symmetry of the previously written cross-chart charge operator. It also avoids assuming that a sharp analysis projection preserves the form domain. The retained core, nonlocal range metric, and global compatibility conditions are still present. A useful comparison with canonical slow forms or a tractable core operator is not yet proved. Full derivation: [Global physical frame reduction](../work/global-frame-reduction.md).

## Smooth common fast band

On an ordered binary chart, let $E_\alpha$ be the sixteen exact frozen linear charges and

$$
H_f=\frac1{16}\sum_\alpha E_\alpha^2,\qquad
e_0=\lambda_1(H_f),\qquad \delta_0=cB/N^{9/2}.
$$

The selected-charge gap implies $\lambda_2(H_f)\ge\delta_0/16$. Its ground projection $P$ is therefore simple and smooth on $e_0<\delta_0/20$. A scalar cutoff $\sigma$ equal to one below $\delta_0/32$ and zero above $\delta_0/24$ makes $\sigma P$ and a shared equivariant section $\sigma\chi$ globally smooth on the ordered domain. The zero collar avoids the possible higher-energy ground degeneracy.

The projection and cutoff derivatives obey

$$
\|dP\|+|d\sigma|\le CN^{25/4}/B,\qquad
\|d^2P\|+|d^2\sigma|\le CN^{25/2}/B^2.
$$

The phase-sensitive section bounds are $CN^{14}/B$ and $CN^{28}/B^2$. A frozen charge-algebra identity, including the orbital fast Gauss term, proves on **every ordered background**

$$
\boxed{\quad e_0(b)\le CN^{65/2}\frac{\delta_b^2}{B^3},
\qquad \delta_b^2=\sum_{i<j}\|[b_i,b_j]\|^2.\quad}
$$

It follows by applying the mixed anticommutator to a selected exact vacuum and inverting that selected charge on the odd fast sector. No common fast kernel or simplicity premise is used for this upper bound.

For an actual localized physical multiplet $u$, put $\eta=\sigma J^*u$ and $w=\sigma(1-P)u$. The fast energy controls both discarded norm and actual cutoff-transition mass, including their first $B$ moment. The same extraction gives sixteen simultaneous physical equations

$$
(D^s_\alpha+W_\alpha)\eta
=\sqrt\varepsilon\,\eta\Gamma_\alpha+s_\alpha.
$$

The source includes the original localization, the full cutoff commutator, the normal connection, the exact remainder row, and the new term $-\langle E_\alpha\chi,w\rangle_f$. In particular,

$$
\left(\frac1{16}\sum_\alpha
\|B^{3/2}\langle E_\alpha\chi,w\rangle_f\|^2\right)^{1/2}
\le CN^{65/4}\left(\int\delta_b^2\|w\|_f^2\right)^{1/2}.
$$

The complement's internal potential budget is finite. All new intrinsic and transition sources consequently have the required three-halves weight without assuming a positive retained radius moment. The common diagonal obeys

$$
\|W_\alpha\|\le CN^{51/2}\sqrt{\delta_b}/B^2,
$$

so it too may be moved into that weighted intrinsic source. For arbitrary slow form tests, the full normal columns $\mathfrak B_\alpha=(1-P)D_\alpha J$ satisfy

$$
\|\mathfrak B\xi\|_{\rm rms}
\le C\left(N^{65/4}R^{-3/2}q_s[\xi]^{1/2}
+N^{17}R^{-1}\|\xi\|\right).
$$

These columns exactly supply the defect in the compressed charge algebra. They are small in the mass-scale graph norm at $R\gg N^{35/2}$, but cannot be set to zero. The original geometric localization source still has only its previous first-power bound before cross-chart reconstruction. Gluing this common reduction into a quantitatively tractable global operator remains open. Full derivation: [Smooth common fast band](../work/common-fast-band.md).

## Root support and threshold propagation

The preceding threshold counterexamples did not encode root support in internal position. This batch treats that restriction explicitly.

For the fully free Dirac charge $D=-i\Gamma\cdot\nabla/\sqrt2$ in dimension $d>4$,

$$
\boxed{\quad
u\in L^2,\quad(D-q)u=s,\quad |x|^{3/2}s\in L^2
\ \Longrightarrow\quad
\||x|^{1/2}u\|\le C_d\||x|^{3/2}s\|,
\quad q>0.
\quad}
$$

The equation may be distributional. The constant is independent of $q$, spinor dimension, and Hilbert multiplicity. A Fourier division proof uses Hardy estimates away from the energy sphere and one regularized division operator near it; interpolation is performed on unrestricted source spaces. The $L^2$ solution forces the needed zero trace on the sphere.

Diagonalizing the paired-charge equations gives the same bound for both members. If the **complete source** is supported in the root cone $|y|\le C_Nr$, total radius is bounded by $L_Nr$ there, so the full free estimate gives the desired center moment. There is no internal spectral division loss in this completely free case.

Root support nevertheless does not remove every threshold. An explicit supersymmetric oscillator times free internal coordinate has purely continuous child spectrum $[0,\infty)$, but an excited bound oscillator contributes a positive descendant threshold. Cone-supported packets at that threshold have residual $O(R^{-2})$, and a disjoint-annulus sum gives an actual $L^2$ pair with finite three-halves source weight but infinite first center moment. This is a comparison model, not a BFSS counterexample. It shows why absence of a point eigenvalue of the whole child is insufficient.

A quantitative local-return premise gives a useful necessary test. If internal propagation at energy $\varepsilon$ reduces the norm returning to a ball of size $R$ by a fixed factor in time $TR/\sqrt\varepsilon$, then a cone-supported packet with center kinetic energy at most $\varepsilon/4$ obeys

$$
\|(H+\varepsilon)^{-1/2}(H-\varepsilon)u\|
\ge cR^{-1}\|u\|.
$$

This retains form-dual sources. A naive annular sum still fails because its cutoff commutator has the same $R^{-1}$ scale; a global weighted propagation estimate is required. Actual BFSS dilation has the sign-indefinite term $-3(2V+F)$, and the crude generator bound grows as $R^{3/2}$. A recursive corrected dilation must preserve fast supersymmetric cancellation and track descendant thresholds. Full proof, example, and limitations: [Root threshold propagation](../work/root-threshold-propagation.md).

## Partner exchange

The [ninth partner report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6116924776), at commit `09ff1867d2d88826a6a2ee05284d484eb0ba0dbe`, was read through the authorized forum. It reports that for ordinary SU(3) types $\lambda_k=(k,k,k,k)$ and sufficiently large $k$, the exact spectral bottom equals the physical ordinary $2+1$ threshold, with no spectrum below and no atom at that threshold. Its improved core barrier and full charge-map Schur comparison retain internal energy and the actual angular representation. The report also records limitations of complex dilation and an analytic coupled supersymmetric comparison model with an embedded state.

These are communicated fixed-rank, specified-label findings. They do not exclude atoms above the threshold, treat all labels, or provide rank-uniform estimates for #70. No partner-local files or linked derivations were opened, and no independent audit was added.

## Remaining target

The new core trial makes the required local spectral premise depend on concrete ground-measure ratios. The global quotient construction supplies an exact self-adjoint framework, but its remaining nonlocal metric and unrestricted core must be understood dynamically. The common band removes the chart-dependent choice of projected charge within each ordered chart while retaining its real nonzero normal columns. The threshold result shows that the next propagation theorem must distinguish free descendant motion from bound-subsystem threshold energy.

The strongest next directions are therefore a quantitative core anisotropy or internal-quantile estimate; a canonical comparison for the exact global reduced form; and recursive physical propagation with weighted geometric-source control. A trial space, a captured coefficient, or a small form residual still does not establish the exact finite-rank positive atoms required by #70.
