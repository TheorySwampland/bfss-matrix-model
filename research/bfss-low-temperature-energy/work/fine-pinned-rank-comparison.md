# Fine pinned rank comparison

At Gaussian resolution \(1/N\), the complete actual rank expression admits a one-sided conditioning transfer of order \(1/n\), uniformly over all \(N>n\), including unbounded rank ratios. The proof retains the sign of the charge-entropy change and spends the original corner Cartan entropy. The logarithmic record entropy is divided only by the full-rank dimension. At this finer resolution the recorded divergence to genuine full-rank pinned Gibbs states is \(O(1)\); both actual sector and joint remainders consequently differ from explicit true-pinned modular expectations by nonnegative \(O(1)\) terms. Their corner-normalized error is \(O(n^{-2})\).

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The arbitrary-resolution instrument, finite countable charge sums, and exact pressure identity in [Gaussian Gram conditioning](gaussian-gram-conditioning.md), the recorded Gibbs estimate in [Gaussian pinned Gibbs comparison](gaussian-pinned-gibbs.md), and the general [overlap carrier inequality](overlap-carrier-compensation.md) are completed inputs. Their proofs are not repeated. The new one-sided transfer, modular reduction, and assembled comparison are proved below. The [independent review](fine-pinned-rank-comparison-review.md) checks the complete source.

## Fine ensemble

Fix \(m>0\), a compact positive inverse-temperature interval \(I\), \(\beta\in I\), \(N>n\ge2\), and a fixed pin strength \(\kappa>0\). Set

\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
x=n/N,\qquad \alpha=d_n/d,\qquad
\gamma=\frac{n(n-1)}{N(N-1)},\qquad
\Pi_r=\frac{\log Z_{r,m}^s(\beta)}{r^2-1}.
\tag{1}
\]

Let \(\rho=\rho_{N,m,\beta}\) be the original full-singlet Gibbs state. Take a fresh copy of the complete Gaussian instrument at \(\epsilon=1/N\), with actual probabilities \(p_j\), physical branches \(\rho_j\), and forgotten state \(\bar\rho=\sum_jp_j\rho_j\). The bins are integrals of the continuum Kraus outputs; they are not efficient single-Kraus substitutes. Every boson, fermion, and outcome is retained. Put

\[
\begin{gathered}
Q_{IJ}=\frac1N\operatorname{Tr}(X_IX_J),\qquad
R^2=\sum_I\operatorname{Tr}X_I^2,\qquad
\langle R^2\rangle_\rho\le C_RN,\\
e_\epsilon=\frac{5\langle R^2\rangle_\rho}{2N^3\epsilon^2}
=\frac{5\langle R^2\rangle_\rho}{2N}\le\frac52C_R,\qquad
H_J:=H(p_j)\le45\log N+C_{m,I}.
\end{gathered}
\tag{2}
\]

The constants are uniform in the two ranks and in \(\beta\in I\). They may depend on the fixed mass and need not persist through its removal. The actual Gibbs state obeys the completed color-entropy bound \(S(\rho_L)\le\Lambda\dim L\).

For any fixed color subspace \(L\), including all its species, the completed instrument gives finite quantities

\[
\begin{gathered}
\Delta_L=S(\bar\rho_L)-S(\rho_L),\qquad
\chi_L=S(\bar\rho_L)-\sum_jp_jS((\rho_j)_L),\qquad
\delta S_L=\Delta_L-\chi_L,\\
0\le\Delta_L\le\Delta_N\le\beta e_\epsilon,\qquad
0\le\chi_L\le H_J,\qquad
\mathfrak D_0:=\sum_jp_jD(\rho_j\Vert\rho)
=\beta e_\epsilon-\delta S_N.
\end{gathered}
\tag{3}
\]

Use \(b_\epsilon=\beta e_\epsilon\) as a convenient upper bound on every \(\Delta_L\). The smaller pointer bound may also be retained. All branch entropies and their averages are finite before subtraction. The original separate form moments and fourth radial moment remain integrable over the branches. These facts hold at every positive resolution in the completed source, so choosing \(1/N\) changes no domain assumption.

Let \(A\) be the complete \(su(n)\) corner, \(B=A^\perp\), \(D\) the full Cartan color subspace, and \(D_A\subset D\) the corner Cartan part. Write \(h=S(\rho_{D_A})\) and \(h_j=S((\rho_j)_{D_A})\). The actual corner charge laws are \(s_\lambda\) and \(s_{j\lambda}\). The instrument commutes with the corner isotypic projections, and hence

\[
\sum_jp_js_{j\lambda}=s_\lambda,\qquad
\delta H_{\rm ch}
:=\sum_jp_jH(s_{j\cdot})-H(s_\cdot)
=-I(J:\lambda)\le0,\qquad
h\le\Lambda(n-1).
\tag{4}
\]

The mutual information in (4) concerns the bin and the actual corner charge. It is distinct from the divergence between actual and pinned bin laws used below.

## Exact one-sided transfer

Use the original natural corner dilation \(A\mapsto x^{-1/2}A\). Let \(E[\sigma]\) be the full rank-\(N\) energy and \(E_A[\sigma]\) the dilated rank-\(n\) corner energy of an even full physical state \(\sigma\) with the finite moments above. The exact Haar coefficient identity is

\[
E_A[\sigma]=\alpha(E[\sigma]+k[\sigma]),\qquad
k[\sigma]=(1-x)\langle W_N-V_N\rangle_\sigma
-(1-\sqrt x)\langle F_N\rangle_\sigma.
\tag{5}
\]

Here \(W_N\) is the nonnegative bracket quartic of the completed corner comparison; the original signed Yukawa operator \(F_N\) is retained. For the original branches, \(\sum_jp_jk[\rho_j]=k[\rho]\) and \(\sum_jp_jE[\rho_j]=E[\rho]+e_\epsilon\).

Let \(\Gamma_\lambda=e^{-\beta H_{n,m,\lambda}}/Z_\lambda\) be the prescribed rank-\(n\) multiplicity Gibbs states, \(d_\lambda\) their carrier dimensions, and
\(a_\lambda=\log Z_\lambda-\log d_\lambda-\log Z_n^s\).
Use the original sector remainder \(R_{\rm sec}\), carrier entropy \(L_A\), and overlap sum
\(\mathcal J=S_A-h-\gamma S_N+\gamma S_D\).
The retained expression and its exact entropy correction are

\[
\begin{aligned}
\mathcal K[\sigma]
&=\frac{\langle a_\lambda\rangle_\sigma+2L_A[\sigma]-R_{\rm sec}[\sigma]}{d_n}
+\frac{\beta k[\sigma]}d-\frac{\mathcal J[\sigma]}{\gamma d},\\
\mathcal K[\sigma]+e_{N,n}[\sigma]
&=\Pi_N-\Pi_n-\frac{D(\sigma\Vert\rho)}d,\\
e_{N,n}[\sigma]
&=\frac{H_{\rm ch}[\sigma]}{d_n}
+a_{N,n}S_A-\frac{S_{D_A}}{\gamma d}+\frac{S_D}{d},\\
a_{N,n}
&:=\frac1{\gamma d}-\frac1{d_n}
=\frac{N-n}{n\,d_n(N+1)}\ge0.
\end{aligned}
\tag{6}
\]

All sector energies, partition logarithms, and entropy series are finite by the completed countable argument. In particular the negative tail of \(\log Z_\lambda\) is controlled by the original sector energy, and average preservation of the charge law inherits its absolute summability. The symbol \(e_{N,n}\) denotes this entropy correction, not the kinetic increase \(e_\epsilon\).

Subtract (6) for the actual input from its branch average. The exact result is

\[
\begin{aligned}
\mathcal K[\rho]-\sum_jp_j\mathcal K[\rho_j]
&=\delta e_{N,n}+\frac{\mathfrak D_0}{d},\\
\delta e_{N,n}
&=-\frac{I(J:\lambda)}{d_n}
+a_{N,n}\delta S_A-\frac{\delta h}{\gamma d}
+\frac{\delta S_D}{d}.
\end{aligned}
\tag{7}
\]

It is useful to keep the actual label conditional mutual information. On the original undilated classical–quantum state \(\Omega^0=\bigoplus_jp_j\rho_j\), define

\[
\mathcal I_D:=I(J:D^\perp\mid D)_{\Omega^0}
=\chi_N-\chi_D\in[0,H_J].
\tag{8}
\]

All its entropies are finite. Each CAR restriction uses a compatible tensor ordering for the indicated disjoint color spaces; evenness permits these particular entropy identities. Combining the last term of (7) with (3) gives

\[
\begin{aligned}
\mathcal K[\rho]-\sum_jp_j\mathcal K[\rho_j]
={}&-\frac{I(J:\lambda)}{d_n}
+a_{N,n}(\Delta_A-\chi_A)
+\frac{h-\sum_jp_jh_j}{\gamma d}\\
&+\frac{\beta e_\epsilon-(\Delta_N-\Delta_D)+\mathcal I_D}{d}.
\end{aligned}
\tag{9}
\]

This is an exact finite identity. In particular the label entropy need not be paid at corner scale. Use \(\Delta_D\le\Delta_N\), \(\Delta_A\le b_\epsilon\), \(\chi_A\ge0\), \(h_j\ge0\), and (4). The new one-sided transfer is

\[
\boxed{
\begin{aligned}
\mathcal K[\rho]
&\le\sum_jp_j\mathcal K[\rho_j]
-\frac{I(J:\lambda)}{d_n}+\varepsilon_{\rm fine},\\
\varepsilon_{\rm fine}
&:=\frac{\Lambda N}{n(N+1)}
+a_{N,n}b_\epsilon
+\frac{\beta e_\epsilon+\mathcal I_D}{d}.
\end{aligned}}
\tag{10}
\]

Every term defining \(\varepsilon_{\rm fine}\) is nonnegative. The only Cartan estimate is for the original Gibbs state; no uniform bound is imposed on every selected \(h_j\).

The rank coefficient and the full-rank logarithm obey

\[
a_{N,n}\le\frac1{n d_n},\qquad
d\ge n(n+2),\qquad
\frac{\log N}{N^2-1}\le\frac{\log n}{n^2-1}
\quad(N>n\ge2).
\tag{11}
\]

For the last inequality, the derivative of \(\log t/(t^2-1)\) has the sign of \(1-t^{-2}-2\log t<0\) for \(t>1\). Equations (2), (8), and (11) therefore give

\[
\boxed{\qquad
\varepsilon_{\rm fine}
\le\frac{\Lambda}{n}
+C_{m,I}\frac{1+\log n}{n^2}
=O_{m,I}(n^{-1})
\qquad(N>n\ge2).
\qquad}
\tag{12}
\]

This is a uniform one-sided estimate. It is not obtained by substituting \(1/N\) into the old absolute transfer bound, which would leave a nonuniform \(\log N/n^2\). The charge-entropy sign and the original Cartan entropy are what remove that loss.

## True pinned reference

Use the raw bin centers \(C_j=\epsilon j\in\operatorname{Sym}_9(\mathbb R)\), with no positive-cone projection in the pin. Define on the original full-singlet space

\[
\begin{gathered}
U_j=\kappa N^2\|Q-C_j\|_{\mathrm F}^2,\qquad
\Gamma_j^{\rm pin}
=\frac{e^{-\beta(H_{N,m}+U_j)}}{Z_j^{\rm pin}},\qquad
r_j=\frac{Z_j^{\rm pin}}{\sum_\ell Z_\ell^{\rm pin}},\\
\Omega=\bigoplus_jp_j\mu_j,\qquad
\Xi=\bigoplus_jr_j\nu_j,\qquad
\mu_j=U_x\rho_jU_x^*,\qquad
\nu_j=U_x\Gamma_j^{\rm pin}U_x^* .
\end{gathered}
\tag{13}
\]

Here \(U_x\) is the fixed natural corner dilation. The pinned Hamiltonian is the positive closed form sum, and \(r_j\) is its normalized partition law. The two classical laws \(p_j,r_j\) need not agree. The reference \(\nu_j\) is a genuine transformed full-rank Gibbs state, and every marginal below is its true marginal.

The completed recorded-pin estimate, at this resolution, gives the finite identity and uniform bound

\[
\begin{aligned}
\mathfrak D_{\rm pin}
&:=D(\Omega\Vert\Xi)
=D(p\Vert r)+\mathfrak d,\qquad
\mathfrak d:=\sum_jp_jD(\mu_j\Vert\nu_j),\\
0\le\mathfrak D_{\rm pin}
&\le C_{\rm pin}:=
45\log\!\left(1+\sqrt{\frac{\pi}{\beta\kappa}}\right)
+\frac52\beta C_R+\frac{225}{2}\beta\kappa .
\end{aligned}
\tag{14}
\]

The bin entropy has already cancelled from this bound. It is uniform for \(N>n\ge2\) at fixed \(m,I,\kappa\). The underlying proof uses the actual center law, positive Gram pins, the exact IMS identity, and the finite Gaussian lattice bound. No pin-separation theorem is needed here.

Let

\[
\mathfrak d_A=\sum_jp_jD(\mu_{A,j}\Vert\nu_{A,j}),\qquad
\mathfrak d_B=\sum_jp_jD(\mu_{B,j}\Vert\nu_{B,j}).
\tag{15}
\]

Data processing gives \(0\le\mathfrak d_A,\mathfrak d_B\le\mathfrak d\). Both joint states in a branch have embedded \(SU(n)\)-singlet support, although their corner marginals can be charged. With actual charges \(s_{j\lambda}\) and pinned charges \(q_{j\lambda}\), write

\[
\begin{aligned}
\mu_{A,j}
&=\bigoplus_\lambda s_{j\lambda}\frac{I_{V_\lambda}}{d_\lambda}
\otimes\sigma_{j\lambda},&
\nu_{A,j}
&=\bigoplus_\lambda q_{j\lambda}\frac{I_{V_\lambda}}{d_\lambda}
\otimes\zeta_{j\lambda},\\
\mu_{B,j}
&=\bigoplus_\lambda s_{j\lambda}\frac{I_{V_\lambda^*}}{d_\lambda}
\otimes\tau_{j\lambda},&
\nu_{B,j}
&=\bigoplus_\lambda q_{j\lambda}\frac{I_{V_\lambda^*}}{d_\lambda}
\otimes\upsilon_{j\lambda}.
\end{aligned}
\tag{16}
\]

The complete boundary is retained. Actual probabilities and conditional boundary states are not replaced by the reference ones.

## Finite modular expectation

Finite actual average entropies and (14)–(15) prove that the three nonnegative cross-entropy sums
\(\sum_jp_j\operatorname{Tr}\mu_{L,j}[-\log\nu_{L,j}]\), \(L=AB,A,B\), are finite. For the corner, the direct-sum expression is

\[
\sum_jp_j\operatorname{Tr}\mu_{A,j}[-\log\nu_{A,j}]
=\sum_{j,\lambda}p_js_{j\lambda}
\left[-\log q_{j\lambda}+\log d_\lambda
+\operatorname{Tr}\sigma_{j\lambda}[-\log\zeta_{j\lambda}]\right].
\tag{17}
\]

Every summand in the bracket is nonnegative. Tonelli establishes separate summability of the charge and multiplicity cross entropies before subtraction. In particular every occupied actual sector has \(q_{j\lambda}>0\) and the required support inclusion. The original cross entropy against \(\Gamma_\lambda\), all sector energies, and all weighted \(\log Z_\lambda\) were already proved summable in the completed Gaussian source. These facts justify the following scalar functionals:

\[
\begin{aligned}
\mathfrak M_{\rm sec}
&:=\sum_{j,\lambda}p_js_{j\lambda}
\operatorname{Tr}\sigma_{j\lambda}
\bigl(\log\zeta_{j\lambda}-\log\Gamma_\lambda\bigr),\\
\mathfrak M_{\rm joint}
&:=\sum_jp_j\left[
\beta E_{A,j}
+\operatorname{Tr}\mu_j\log\nu_j
-\operatorname{Tr}\mu_{B,j}\log\nu_{B,j}
-L_j+\sum_\lambda s_{j\lambda}\log Z_\lambda
\right].
\end{aligned}
\tag{18}
\]

Each difference in (18) means a difference of separately finite expectations. No self-adjoint realization of a sum of unrelated unbounded logarithms is asserted. The first functional compares the true pinned corner multiplicity logarithm with the prescribed lower-rank one. The second keeps the true pinned boundary logarithm and the complete joint state; its conditional mean-force expression is formally \(\beta H_{n,m}+\log\nu_j-I_A\otimes\log\nu_{B,j}\), interpreted only in these finite expectations.

The sector remainder is \(R_{{\rm sec},j}=\sum_\lambda s_{j\lambda}D(\sigma_{j\lambda}\Vert\Gamma_\lambda)\). The actual joint reference remains

\[
\mathcal T_j
=\bigoplus_\lambda s_{j\lambda}
|\Omega_\lambda\rangle\langle\Omega_\lambda|
\otimes\Gamma_\lambda\otimes\tau_{j\lambda},
\qquad
R_{{\rm joint},j}=D(\mu_j\Vert\mathcal T_j).
\tag{19}
\]

Here \(|\Omega_\lambda\rangle\) is the invariant carrier pair. This reference uses each branch's own boundary state. Support inclusion, finite cross entropy, and the identity
\(R_{{\rm joint},j}=\beta E_{A,j}+S_{B,j}-S_{N,j}-L_j+\sum_\lambda s_{j\lambda}\log Z_\lambda\)
are the completed joint convention. Coherence between charges remains in \(S_{N,j}\).

Define the actual charge divergence, corner multiplicity divergence, boundary multiplicity divergence, and conditional loss by

\[
\begin{aligned}
\mathfrak q&:=\sum_jp_jD(s_{j\cdot}\Vert q_{j\cdot}),\\
\mathfrak a&:=\sum_{j,\lambda}p_js_{j\lambda}
D(\sigma_{j\lambda}\Vert\zeta_{j\lambda})
=\mathfrak d_A-\mathfrak q\ge0,\\
\mathfrak b&:=\sum_{j,\lambda}p_js_{j\lambda}
D(\tau_{j\lambda}\Vert\upsilon_{j\lambda})
=\mathfrak d_B-\mathfrak q\ge0,\\
\mathfrak c&:=\mathfrak d-\mathfrak d_B\ge0.
\end{aligned}
\tag{20}
\]

All are finite by the relative-entropy chains and data processing. Expansion of the finite logarithms now yields

\[
\sum_jp_jR_{{\rm sec},j}=\mathfrak M_{\rm sec}+\mathfrak a,\qquad
\sum_jp_jR_{{\rm joint},j}=\mathfrak M_{\rm joint}+\mathfrak c.
\tag{21}
\]

The conditional loss in (20) retains charge coherence. If \(\mathcal P_{\rm ch}\) pinches the common corner charge, and its occupied joint multiplicity states are \(\eta_{j\lambda}\) for \(\mu_j\) and \(\xi_{j\lambda}\) for \(\nu_j\), then

\[
\begin{aligned}
\mathfrak c
={}&\sum_jp_j\left[
D(\mu_j\Vert\nu_j)
-D(\mathcal P_{\rm ch}\mu_j\Vert\mathcal P_{\rm ch}\nu_j)\right]\\
&+\sum_{j,\lambda}p_js_{j\lambda}
\left[D(\eta_{j\lambda}\Vert\xi_{j\lambda})
-D(\tau_{j\lambda}\Vert\upsilon_{j\lambda})\right].
\end{aligned}
\tag{22}
\]

Both lines consist of nonnegative data-processing losses. The first is not silently replaced by the actual charge-coherence entropy: the true pinned reference can itself have charge coherence.

For any fixed \(0\le\theta\le1\), use the same weights in all branches and set
\(R_{\theta,j}=(1-\theta)R_{{\rm sec},j}+\theta R_{{\rm joint},j}\) and
\(\mathfrak M_\theta=(1-\theta)\mathfrak M_{\rm sec}+\theta\mathfrak M_{\rm joint}\).
The exact nonnegative remainder and its quantitative bound are

\[
\boxed{
\begin{aligned}
\mathfrak E_\theta
&:=\sum_jp_jR_{\theta,j}-\mathfrak M_\theta
=(1-\theta)\mathfrak a+\theta\mathfrak c\ge0,\\
\mathfrak E_\theta
&\le\mathfrak d-\mathfrak q-\theta\mathfrak b\\
&\le C_{\rm pin}-D(p\Vert r)-\mathfrak q-\theta\mathfrak b,\\
0\le\frac{\mathfrak E_\theta}{d_n}
&\le\frac{C_{\rm pin}}{d_n}
=O_{m,I,\kappa}(n^{-2}).
\end{aligned}}
\tag{23}
\]

To prove the middle line, use \(\mathfrak a=\mathfrak d_A-\mathfrak q\le\mathfrak d-\mathfrak q\) and \(\mathfrak c=\mathfrak d-\mathfrak q-\mathfrak b\). The upper allowance is nonnegative by the boundary chain. This spends one recorded budget, and retains its classical label divergence, actual charge divergence, and conditional boundary divergence. Unlike the coarser \(1/n\) resolution, this unweighted remainder estimate needs no lower bound on \(n/N\) and no condition \(\theta\le\alpha\).

## Complete upper comparison

Choose a valid overlap coefficient \(\phi\) and set \(\theta=\alpha\phi/\gamma\). The completed theorem supplies \(0\le\phi\le\gamma\) and \(0\le\theta\le\alpha<1\). For example, any integer
\(\max\{1,n-(N-n)\}\le\ell\le n-1\)
gives a valid choice through
\(c=\ell(n-\ell)/[(N-n+\ell)(N-n+\ell-1)]\) and \(\phi=c/(1+c)\).
Its general branch inequality is

\[
\begin{aligned}
\mathcal K[\rho_j]\le{}&
\frac{\langle a_\lambda\rangle_j+2(1-\theta)L_j
-R_{\theta,j}-\theta H(s_{j\cdot})+2\theta h_j}{d_n}\\
&+\frac{\beta k_j}{d}
-\frac{1-\phi}{\gamma d}J_{C,j},
\qquad
J_{C,j}=I(E_A:D_B\mid D_A)_{\rho_j}\ge0 .
\end{aligned}
\tag{24}
\]

In the conditional mutual information, \(E_A\) denotes the off-diagonal corner color space; scalar corner energies elsewhere are written with their state or branch. Every quantity in (24) is evaluated on the original physical Gaussian branch. In particular its Cartan entropy is the actual \(h_j\).

Average (24), use preservation of charge-linear and multiplication terms, and substitute (10) and (23). This proves the complete true-pinned upper comparison

\[
\boxed{
\begin{aligned}
\mathcal K[\rho]\le{}&
\frac{
\langle a_\lambda\rangle_\rho+2(1-\theta)L_A
-\mathfrak M_\theta-\mathfrak E_\theta
-\theta\sum_jp_jH(s_{j\cdot})
+2\theta\sum_jp_jh_j
-I(J:\lambda)}{d_n}\\
&+\frac{\beta k}{d}
-\frac{1-\phi}{\gamma d}\sum_jp_jJ_{C,j}
+\varepsilon_{\rm fine}.
\end{aligned}}
\tag{25}
\]

The nonnegative \(\mathfrak E_\theta\) has a favorable negative coefficient and may be kept. Dropping it makes an upper-bound loss at most \(C_{\rm pin}/d_n\), not an additional required positive error in (25). The label-charge term and the label CMI inside \(\varepsilon_{\rm fine}\) retain their different signs and normalizations. Also
\(\sum_jp_jh_j\le h+b_\epsilon\le\Lambda(n-1)+b_\epsilon\).
The original pressure difference is \(\mathcal K[\rho]\) plus the completed \(O(1/n)\) entropy correction in (6).

## Matched corner output

For each branch fix its chosen energy-lowering, parity-preserving equivariant local corner unitary \(V_j\), with finite output form energy, such as the completed optimized scalar dilation with optional bosonic inversion. Apply this same fixed unitary to both the actual joint state and its true pinned reference:

\[
\mu_j^{\rm out}=V_j\mu_jV_j^*,\qquad
\nu_j^{\rm out}=V_j\nu_jV_j^*,\qquad
E_{A,j}^{\rm out}=E_{A,j}-\alpha G_j,\qquad G_j\ge0.
\tag{26}
\]

The physical construction of this corner work and its finite mean are the completed Gaussian result at arbitrary positive resolution. The boundary states, charge laws, and carrier pairs are unchanged. The recorded and marginal pinned-reference divergences in (14)–(15), and \(\mathfrak q,\mathfrak a,\mathfrak b,\mathfrak c\) in (20), are invariant. The joint output has embedded \(SU(n)\)-singlet support; the corner remains generally charged.

Transporting the true reference with the same unitary preserves its actual-state logarithmic cross entropies. The original lower-rank Gibbs cross entropy changes by exactly the extracted corner energy. Hence

\[
\begin{gathered}
\mathfrak M_{\rm sec}^{\rm out}
=\mathfrak M_{\rm sec}-\beta\alpha\sum_jp_jG_j,\qquad
\mathfrak M_{\rm joint}^{\rm out}
=\mathfrak M_{\rm joint}-\beta\alpha\sum_jp_jG_j,\qquad
\mathfrak E_\theta^{\rm out}=\mathfrak E_\theta,\\
-\frac{\mathfrak M_\theta^{\rm out}}{d_n}
+\frac{\beta}{d}\sum_jp_j(k_j-G_j)
=-\frac{\mathfrak M_\theta}{d_n}+\frac{\beta k}{d}.
\end{gathered}
\tag{27}
\]

Thus (25) can equally use \(\mathfrak M_\theta^{\rm out}\) and \(\sum_jp_j(k_j-G_j)\), with every other term on the original physical branches. The full modular accounting has the exact work cancellation in (27). No second independent pressure gain is claimed, and no full-rank Gibbs variational principle is applied to the local output.

## Remaining estimate

The proved reduction consists of a uniform one-sided \(O(n^{-1})\) transfer and an unweighted \(O(n^{-2})\) replacement of both retained remainders by their true-pinned modular expectations. The original charge laws, classical recorded divergence, conditional boundary information, and label CMI are present throughout. Fine resolution removes the previous extreme-ratio loss in this upper comparison.

The companion [corner Gram pin transport](corner-gram-pin-transport.md) separately controls the cost of splitting the quadratic pin and replacing the complete charged heat/remainder combination by one using a canonical corner pin. Its true full-rank reference and the canonical lower-rank Gibbs reference remain distinct. The estimates here use the original true pinned reference and do not require that transport theorem.

The surviving leading quantity is \(\mathfrak M_\theta\), together with the other charged heat, carrier, overlap, and interaction terms of (25). The direct quadratic pin does not by itself bound the true boundary logarithm \(-\log\nu_{B,j}\) or identify the corner logarithm with that of a canonical rank-\(n\) Gibbs state. No smallness or sign of their complete combination has been proved here. Consequently this comparison does not yet establish full-sequence pressure or energy limits, mass removal, or the specified low-temperature coefficient.
