# Quartic potential instrument

The actual Gaussian measurement of the complete positive commutator potential, at raw width \(w_N=N^{5/4}\), costs \(O_{m,I}(\sqrt N)\) on the original physical Gibbs state. It can be combined with the complete Gram and Yukawa measurements with additive work. The complete physical reference record and finite potential-source changes of size \(O(N^{-1})\) each cost \(O(\sqrt N)\), hence have summable \(O_k(N^{-3/2})\) allowances after fixed-deletion rank normalization. This theorem uses a first potential-label moment; it neither assumes nor proves a uniform second moment of the raw potential label.

Lacia read the full [entry](../ENTRY.md), [problem](../input/problem.md), [task](../msg/quartic-instrument-task18.md), [joint physical theorem](joint-pinned-rank-comparison.md), [weak Gram assembly](../msg/weak-gram-joint-response18.md), and [Yukawa instrument](pinned-yukawa-instrument.md). The heat input is the explicit fixed-mass bound (4) in [Pressure limit](pressure-limit.md). The radial argument below is independent of the fourth-radius argument in [Interacting rank control](interacting-rank-control.md), and has its own [independent force proof](../msg/quartic-force-check18.md). The [complete independent review](quartic-potential-instrument-review.md) checks all twenty-six equations, domains, and countable arguments. The additional measurement changes the actual branch law. No old branch or charge law is imported.

This canonical source promotes the frozen [complete derivation](../msg/quartic-instrument18.md) without changing any mathematical display. Its original [independent review](../msg/quartic-instrument-review18.md) and force proof remain part of the provenance.

## Physical force moment

Fix \(N\ge2\), \(d=N^2-1\), \(m>0\), and \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\). All states and heat traces below are on the prescribed full singlet space, with every fermion retained. Write
\[
H=T+V+F+M,\quad T=-\Delta/(2N),\quad
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,\quad
M=\frac{Nm^2}{2}R^2,\quad R^2=\sum_I\operatorname{Tr}X_I^2,
\quad \rho=e^{-\beta H}/Z.
\tag{1}
\]
The established physical and ambient form bounds give
\[
H\ge M\ge0,\qquad
|F|\le M/2+C_N,\qquad
H\ge T+V+M/2-C_N,\qquad C_N=32d/m^2.
\tag{2}
\]
In particular \(\mathcal Q(H)=\mathcal Q(T)\cap\mathcal Q(V)\cap\mathcal Q(M)\) on the physical space, with equivalent shifted form norms. The exact polynomial gradient has the sign
\[
\nabla_I V=N\sum_J[X_J,[X_J,X_I]],\qquad
\|\nabla V\|^2\le16NR^2V.
\tag{3}
\]
Indeed \(V=-N\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2/4\). Differentiating both occurrences of \(X_I\), cycling the trace, and using \([X_I,X_J]=-[X_J,X_I]\) gives the displayed gradient. With \(a_J=\|X_J\|_{\rm op}\), its squared norm is at most
\(4N^2(\sum_Ja_J^2)\sum_{I,J}\|[X_J,X_I]\|_{\rm HS}^2\), which is at most \(16NR^2V\). The opposite nesting \([X_J,[X_I,X_J]]\) has the wrong gradient sign.

Here is the cutoff proof of the needed mixed moment. Let \(\psi\) be a normalized physical eigenvector, \(H\psi=E\psi\), and put \(f_L(X)=\min\{R(X),L\}\). Bounded Lipschitz multiplication preserves the form domain in (2). Testing the weak eigenvalue equation against \(f_L^2\psi\) and expanding only the kinetic form gives
\[
q_H[f_L\psi]=E\|f_L\psi\|^2+
\frac1{2N}\int |\nabla f_L|^2|\psi|^2
\le E\langle R^2\rangle_\psi+\frac1{2N}.
\tag{4}
\]
This identity can first be proved for smooth bounded radial approximants with uniformly bounded first derivatives, and then passed to \(f_L\) in the separate form norm. The Lipschitz derivative is one almost everywhere on \(0<R<L\) and zero on \(R>L\). No second derivative of \(f_L\) is used.

The eigenstate bound \(\langle R^2\rangle_\psi\le2E/(Nm^2)\) follows from \(H\ge M\). To prove form convergence directly, apply the same identity to the bounded Lipschitz difference \(f_L-f_K\). Its gradient has norm at most one and is supported on \(\{R>\min(L,K)\}\). The right side of this difference identity tends to zero, because \((f_L-f_K)\psi\to0\) in \(L^2\) and the gradient term is bounded by the probability of that tail. Hence \(f_L\psi\) is Cauchy in the closed nonnegative \(H\)-form norm, with \(L^2\) limit \(R\psi\). It follows that \(R\psi\in\mathcal Q(H)\). Letting \(L\to\infty\) in (4), then applying (2), proves the equality and inequalities
\[
\begin{gathered}
q_H[R\psi]=E\langle R^2\rangle_\psi+\frac1{2N},\\
\langle R^2V\rangle_\psi
\le\frac{2E^2}{Nm^2}+C_N\langle R^2\rangle_\psi+\frac1{2N},\\
\langle R^4\rangle_\psi
\le\frac{4E^2}{N^2m^4}+\frac1{N^2m^2}.
\end{gathered}
\tag{5}
\]
The value at \(R=0\) is immaterial since this point has Lebesgue measure zero. In particular the desired mixed force moment was not assumed to justify the cutoff identity.

The fixed-mass heat bounds must be used on the enlarged inverse-temperature band \(I_*=[\beta_-/2,\beta_+]\), corresponding to temperatures up to \(2/\beta_-\). Set
\[
A=\log Z(\beta/2)-\log Z(\beta)\ge0.
\]
The explicit bounds in the heat source give \(A\le a_*N^2\), with a finite constant depending only on \(m,I\). For example one may take
\(a_* =\sup_{\beta\in I}([B_m(\beta/2)]_++\beta c_m)\), using that source's \(B_m,c_m\). The original Gibbs spectral law satisfies
\(\Pr(H>u)\le\min\{1,e^{A-\beta u/2}\}\). Integrating \(2u\Pr(H>u)\) at the cutoff \(u=2A/\beta\) proves
\[
\langle H^2\rangle_\rho
\le\frac4{\beta^2}(A^2+2A+2)\le C_2N^4.
\tag{6}
\]
One possible choice is \(C_2=4(a_*^2+2a_*+2)/\beta_-^2\). The same tail integral gives \(\langle H\rangle\le C_EN^2\), with \(C_E=2(a_*+1)/\beta_-\). Thus (2) supplies \(\langle R^2\rangle\le C_RN\) and \(\langle T\rangle,\langle V\rangle\le C_TN^2\), where \(C_R=2C_E/m^2\) and \(C_T=C_E+32/m^2\). Gibbs averaging (5), by Tonelli, now gives
\[
\begin{gathered}
\langle R^2V\rangle_\rho
\le\left(\frac{2C_2}{m^2}+\frac{32C_R}{m^2}\right)N^3+\frac1{2N},\\
\langle R^4\rangle_\rho\le C_4N^2,\qquad C_4=4C_2/m^4+1/m^2,\\
\langle\|\nabla V\|^2\rangle_\rho\le C_\nabla N^4,
\qquad C_\nabla=32C_2/m^2+512C_R/m^2+8.
\end{gathered}
\tag{7}
\]
No form inequality has been squared, and no single-trace radius improvement is used.

## Complete measurement and work

Use Frobenius coordinates on \(\operatorname{Sym}_9\), and put \(Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J)\), \(Y=F/N^2\), \(w=w_N=N^{5/4}\). The continuum Kraus density and bins are
\[
\begin{gathered}
K_y=(2\pi/N^2)^{-45/4}e^{-N^2\|Q-y\|^2/4},\quad
g_z=(2\pi N^2)^{-1/4}e^{-(F-z)^2/(4N^2)},\quad
a_v=(2\pi w^2)^{-1/4}e^{-(V-v)^2/(4w^2)},\\
L_{y,z,v}=K_yg_za_v,\quad
\mathcal B_j=N^{-1}(j+[-1/2,1/2)^{45}),\quad
\mathcal I_r=N(r+[-1/2,1/2)),\quad
\mathcal J_s=w(s+[-1/2,1/2)),\\
p_\xi\sigma_\xi=
\int_{\mathcal B_j\times\mathcal I_r\times\mathcal J_s}
L_{y,z,v}\rho L_{y,z,v}\,dy\,dz\,dv,
\qquad \xi=(j,r,s),\qquad \bar\rho=\sum_\xi p_\xi\sigma_\xi.
\end{gathered}
\tag{8}
\]
All bins are included; only occupied bins need a normalized branch. Completeness gives \(\sum p_\xi=1\). All Kraus operators are even and gauge invariant. They commute pointwise and preserve full physical support. Their forgotten channels commute and are the mixture of physical unitaries
\(e^{i\zeta\cdot Q+itF+iqV}\), where the independent centered Gaussian parameters have variances \(N^2I_{45}/4,1/(4N^2),1/(4w^2)\).

For any state with finite kinetic form and finite scalar force-square expectation, the scalar channel gives
\[
\operatorname{Tr}T\Phi_V(\sigma)-\operatorname{Tr}T\sigma
=\frac{\langle\|\nabla V\|^2\rangle_\sigma}{8Nw^2}.
\tag{9}
\]
One may use \(e^{-iqV}Pe^{iqV}=P+q\nabla V\) on finite-force form vectors and integrate the centered Gaussian parameter. Equivalently, \(\int a_v\nabla a_v\,dv=0\) and \(\int|\nabla a_v|^2dv=|\nabla V|^2/(4w^2)\). Spatial cutoffs and form convergence prove this for finite-force vectors, and positive spectral decomposition proves the state identity. It is not necessary that the scalar multiplier preserve the kinetic domain on every arbitrary vector of that domain.

Apply the existing Yukawa channel first, followed by Gram and potential. The Yukawa work \(w_F\) includes its nonzero matrix connection, exactly as in the cited instrument theorem. All channels preserve every nonnegative scalar multiplication moment, including the force square. Gram and potential also preserve every spectral function of \(F\). The kinetic output after each step is finite, so (9) and the Gram form identity apply to the successive states. Consequently
\[
\begin{gathered}
W:=\operatorname{Tr}H\bar\rho-\operatorname{Tr}H\rho
=w_F+\frac{5\langle R^2\rangle_\rho}{2N}
+\frac{\langle\|\nabla V\|^2\rangle_\rho}{8Nw^2},\\
0\le W\le w_0+w_1\sqrt N,\qquad
w_0=30+5C_R/2,\qquad
w_1=\sqrt{540C_TC_R}+C_\nabla/8.
\end{gathered}
\tag{10}
\]
This proves additive work on the original Gibbs input, with no force estimate on an unrelated altered state. Commutation of the channels proves the same output and work in every order. The scalar work terms are nonnegative; \(w_F\ge0\) uses physical Gibbs passivity on the original input, as in its source proof.

## Actual law and finite entropy

Write \(C_j=j/N\), \(c_r=r/N\), and \(v_s=sw\). The commuting spectral observables \((Q,F,V)\) have an actual joint law under \(\rho\); conditional on them the pointers are \(y=Q+G_{45}/N\), \(z=F+NG_1\), and \(v=V+wG'_1\), with independent standard Gaussian noises. This is only an evaluation of the complete law (8), not a replacement ensemble. Rounding contributes at most half a bin width in each coordinate. Thus
\[
\begin{gathered}
\sum p_\xi\langle N^2\|Q-C_j\|^2\rangle_\xi\le225/2,\quad
\sum p_\xi\langle N^2(Y-c_r)^2\rangle_\xi\le5/2,\quad
\sum p_\xi\langle (V-v_s)^2/w^2\rangle_\xi\le5/2,\\
\left\|\sum p_\xi(\langle Q\rangle_\xi-C_j)\right\|\le\sqrt{45}/(2N),\quad
\left|\sum p_\xi(\langle Y\rangle_\xi-c_r)\right|\le1/(2N),\quad
\left|\sum p_\xi(\langle V\rangle_\xi-v_s)\right|\le w/2,\\
\sum p_\xi|s|\le\langle V\rangle_\rho/w+\sqrt{2/\pi}+1/2
\le C_TN^{3/4}+\sqrt{2/\pi}+1/2.
\end{gathered}
\tag{11}
\]
The mean squared-error bounds use \(|G+e|^2\le2|G|^2+2|e|^2\); the bias bounds retain the Gaussian's zero mean. Positivity \(V\ge0\) was used in the last line.

The Gram and Yukawa label marginals are the original marginal laws. Their entropy bounds use \(\langle R^4\rangle=O(N^2)\) and \(F^2\le32NdR^2I\), and give \(46\log N+O(1)\). For the new marginal compare with \(q_s\propto e^{-t|s|}\), \(t=N^{-3/4}\). Since \(\sum_se^{-t|s|}=1+2/(e^t-1)\le1+2/t\), finite-partition relative entropy followed by refinement proves
\[
H(p_s)\le t\mathbb E|s|+\log(1+2/t)\le\tfrac34\log N+C,
\qquad H_L:=H(p)\le\tfrac{187}{4}\log N+C.
\tag{12}
\]
The joint label law need not factorize. In particular (12) needs no \(\mathbb E s^2\).

Every occupied branch has finite separate kinetic, quartic, mass, absolute Yukawa and fourth-radius moments, by (7), (10), preservation of nonnegative multiplication expectations, and Tonelli. The centered potential-square mean in (11) also gives a finite \(\langle V^2\rangle_\xi\) for each occupied branch, since \(V^2\le2(V-v_s)^2+2v_s^2\) at a fixed label. Its average over labels is not asserted finite; averaging that last inequality would require a second label moment. Only the centered square has the finite mean needed below.

The full branch energies and their mean are finite. A physical heat trace at any smaller positive inverse temperature bounds their entropies by Gibbs variation; hence \(S(\bar\rho)\), \(S(\rho)\), and \(\sum p_\xi S(\sigma_\xi)\) are finite. Concavity for the random-unitary forgotten channel and the countable Holevo bound give, with \(\delta S=\sum p_\xi S(\sigma_\xi)-S(\rho)\),
\[
-H_L\le\delta S\le\beta W,\qquad
\mathfrak D_0:=\sum p_\xi D(\sigma_\xi\Vert\rho)
=\beta W-\delta S\le\beta W+H_L.
\tag{13}
\]
This is the original-state budget for the new ensemble.

## True reference domain and lattice sum

To include the weak Gram choice, fix \(0\le\delta\le1/2\) and \(g_N=\kappa_0N^{-\delta}>0\), with fixed \(\kappa_0,\kappa_F,\kappa_V>0\). The endpoint \(\delta=0\) is a fixed-strength Gram pin. For \(z=(S,u,h)\), define
\[
\begin{gathered}
C_j(S)=C_j-S/(2g_N),\quad c_r(u)=c_r-u/(2\kappa_F),\quad
v_s(h)=v_s-hw^2/(2\kappa_V),\\
U_\xi(z)=g_NN^2\|Q-C_j(S)\|^2
+\kappa_FN^2(Y-c_r(u))^2+\frac{\kappa_V}{w^2}(V-v_s(h))^2,\\
\widehat Z_{\xi,a}(z)=\operatorname{Tr}_{\rm phys}e^{-\beta(H+aU_\xi(z))},\quad
\Gamma_\xi(z)=e^{-\beta(H+U_\xi(z))}/\widehat Z_{\xi,1}(z),\quad a>0.
\end{gathered}
\tag{14}
\]
At each finite rank, all labels, translations and positive strengths have the same dense closed positive-sum domain
\[
\mathcal D_N=\mathcal Q(H)\cap\mathcal Q(R^4)\cap\mathcal Q(V^2).
\tag{15}
\]
Here \(\mathcal Q(R^4)\) and \(\mathcal Q(V^2)\) mean finite integrals of these positive multipliers. For Gram, \(R^4/(9N^2)\le\|Q\|^2\le R^4/N^2\); a translated square has the same integrability domain. For Yukawa, \(F^2\le(64d/m^2)H\) as a physical form, so its translated square imposes no additional domain. For the new pin, \((V-v)^2\) has exactly the same integrability domain as \(V^2\). Closedness is the closed positive-form sum theorem, or directly completeness in the sum of the three positive form norms. Compactly supported smooth physical vectors lie in the intersection and are dense by averaging the ambient compactly supported core over the compact gauge group. No uniform coercivity constant as \(g_N\to0\) is required at fixed rank.

Equation (11) and the branch facts following (12) show that every occupied branch is an admissible mixed-state form trial for (14), with finite mean \(\langle H+U_\xi(z)\rangle_\xi\) on bounded source bands. This remains true although the uncentered \(V^2\) mean over the labels has not been bounded.

The restricted form Hamiltonians in (14) are nonnegative, densely defined, and have compact resolvent. Min–max gives \(0<\widehat Z_{\xi,a}(z)\le Z\), including at every smaller positive inverse temperature. Their Gibbs states are faithful on the full physical Hilbert space, because \(e^{-\beta K}\) has zero kernel for a self-adjoint finite-below \(K\); the positive trace normalizes them. Their energy and individual pin moments are finite before an actual branch trial is used.

The three pins commute as multiplication operators. In their joint spectral calculus, sum the nonnegative exponentials over \((j,r,s)\). The one-dimensional lattice inequality \(\sum_{l\in\mathbb Z}e^{-c(t-l)^2}\le1+\sqrt{\pi/c}\), uniformly in \(t\), gives
\[
\begin{gathered}
0<\mathcal Z_a(z):=\sum_\xi\widehat Z_{\xi,a}(z)\le e^{\ell_{a,N}}Z,\\
\ell_{a,N}=45\log\left(1+\sqrt{\frac\pi{\beta a g_N}}\right)
+\log\left(1+\sqrt{\frac\pi{\beta a\kappa_F}}\right)
+\log\left(1+\sqrt{\frac\pi{\beta a\kappa_V}}\right)
=O(1+\log N).
\end{gathered}
\tag{16}
\]
Indeed physical Golden–Thompson for the closed form sum bounds each heat trace by \(\operatorname{Tr}_{\rm phys}(e^{-\beta H/2}e^{-\beta aU_\xi(z)}e^{-\beta H/2})\). Its form version follows by bounded potential truncation and form convergence. Monotone summation of these nonnegative trace expressions and the joint spectral lattice inequality give (16). Only gauge-invariant multipliers are used, so their restrictions and the complete physical heat operator are legitimate. There is no projection of an ambient Gibbs state.

## Complete record and pin moment

On \(\|S\|\le b_G/N\), \(|u|\le b_F/N\), \(|h|\le b_V/N\), expansion of the three squares and the signed mean-bias estimates (11) give
\[
\begin{gathered}
\overline U(z):=\sum p_\xi\langle U_\xi(z)\rangle_\xi\le U_{b,N},\\
U_{b,N}=\frac{225}2g_N+\frac52(\kappa_F+\kappa_V)
+\frac{\sqrt{45}b_G+b_F}2+\frac{b_V}2N^{1/4}
+\frac{b_G^2}{4g_N}+\frac{b_F^2}{4\kappa_F}
+\frac{b_V^2}{4\kappa_V}N^{1/2}=O(\sqrt N).
\end{gathered}
\tag{17}
\]
In particular the zero-source potential-pin mean is at most \(5\kappa_V/2\). Define the genuine positive-pin law \(r_\xi(z)=\widehat Z_{\xi,1}(z)/\mathcal Z_1(z)\). Gibbs variation with the actual branch trial bounds each heat logarithm below by \(S(\sigma_\xi)-\beta\langle H+U_\xi(z)\rangle_\xi\), while positive-pin ordering bounds it above by \(\log Z\). These are integrable bounds under \(p\), before subtraction. Equations (12), (13), and (17) therefore justify the exact countable record identity
\[
\begin{aligned}
\mathfrak D(z)&:=D(p\Vert r(z))+\sum p_\xi D(\sigma_\xi\Vert\Gamma_\xi(z))\\
&=\log\frac{\mathcal Z_1(z)}Z+\beta(W+\overline U(z))-H_L-\delta S\\
&\le\mathcal C_N(z):=\ell_{1,N}+\beta(W+\overline U(z))
\le C\sqrt N.
\end{aligned}
\tag{18}
\]
All logarithmic and entropy terms are separately finite. In particular the complete record, including the actual classical label discrepancy, has a sublinear bound without an additional uncancelled label entropy.

Compare strengths one and one half at the same translated centers. The Gibbs variational inequality gives
\(\beta\langle U_\xi(z)\rangle_{\Gamma_\xi(z)}/2
\le\log\widehat Z_{\xi,1/2}(z)-\log\widehat Z_{\xi,1}(z)\).
For its averaged upper bound, apply the actual trial to the second logarithm and the countable log-sum inequality with (16) to the first. Using \(H_L+\delta S\ge0\) yields the chosen true reference's own pin-moment bound
\[
\sum p_\xi\langle U_\xi(z)\rangle_{\Gamma_\xi(z)}
\le P_{b,N}:=\frac{2\ell_{1/2,N}}\beta+2W+2U_{b,N}
\le C_P\sqrt N.
\tag{19}
\]
The constant \(C_P\) is rank independent on the fixed band. For example bound \(\ell_{a,N}\) by \(L_a+(45\delta/2)\log N\), replace \(N^\delta,N^{1/4},1,\log N\) by \(\sqrt N\), and use the explicit constants in (10) and (17). No moment of another reference is substituted into (19).

## Countable first derivative

The genuine source Hamiltonian and the scalar-inclusive pressure are
\[
\begin{gathered}
K_\xi(z)=H+U_\xi(0)+N^2\operatorname{tr}(SQ)+uF+hV
=H+U_\xi(z)+s_\xi(z)I,\\
s_\xi(z)=N^2\left[\operatorname{tr}(SC_j)+uc_r
-\frac{\|S\|^2}{4g_N}-\frac{u^2}{4\kappa_F}\right]
+hv_s-\frac{h^2w^2}{4\kappa_V},\\
\Psi(z)=\sum p_\xi\bigl[\log\widehat Z_{\xi,1}(z)-\beta s_\xi(z)\bigr],
\qquad \mathcal P_z=\bigoplus_\xi p_\xi\Gamma_\xi(z).
\end{gathered}
\tag{20}
\]
The scalar cancels in normalized states, but remains in \(\Psi\). Only the positive-pin heat sum in (16) defines a reference label law.

The following domination establishes the countable derivative using no second potential-label moment. Enlarge each source bound slightly, writing \(b'_G,b'_F,b'_V\), and set \(E_\xi=\langle H\rangle_\xi\), \(U_\xi^0=\langle U_\xi(0)\rangle_\xi\). The square inequality gives \(\langle U_\xi(z)\rangle_\xi\le2U_\xi^0+D_N/2\), where
\(D_N=(b'_G)^2/g_N+(b'_F)^2/\kappa_F+(b'_V)^2w^2/(\kappa_VN^2)\).
Temperature convexity, the heat bound at \(\beta/2\), and the actual branch trial at \(\beta\) give
\[
\begin{gathered}
\langle H+U_\xi(z)\rangle_{\Gamma_\xi(z)}\le M_\xi,
\qquad M_\xi=\frac2\beta[\log Z(\beta/2)]_++2E_\xi+4U_\xi^0+D_N,\\
\sum p_\xi M_\xi<\infty,\\
\langle |V|\rangle_{\Gamma_\xi(z)}
\le |v_s(h)|+\frac w{\sqrt{\kappa_V}}\sqrt{M_\xi}.
\end{gathered}
\tag{21}
\]
The analogous first-moment bounds are \(\langle\|Q\|\rangle\le\|C_j(S)\|+\sqrt{M_\xi}/(N\sqrt{g_N})\) and \(\langle|F|\rangle\le N^2|c_r(u)|+N\sqrt{M_\xi/\kappa_F}\). These follow from the commuting spectral calculus and Cauchy–Schwarz. Their right sides are \(p\)-integrable, uniformly on the larger band: the old Gram and Yukawa center second moments suffice for their first moments, and (11) supplies \(\sum p_\xi|v_s|<\infty\). Also \(\sum p_\xi\sqrt{M_\xi}<\infty\). The heat trials and the scalar in (20) give an integrable dominator for the functions themselves.

Here is a fixed-label justification of the first derivative that does not require a countable second derivative. Source insertions are infinitesimally form bounded with respect to the positive pinned form, by \(|a|\le\varepsilon a^2+(4\varepsilon)^{-1}\) on each translated observable. Expansion of the pin squares therefore makes their common-domain forms continuous in relative form norm, so their operators are norm-resolvent continuous. Choose finite spectral projections at cutoffs outside the spectrum at the fixed parameter; these projections and their compressed heat operators are continuous nearby. Individual eigenprojections are not required to remain continuous through an eigenvalue crossing. The ordered eigenvalues dominate those of \(H\), independently of the nearby parameter. The finite heat trace of \(H\) thus gives a uniformly summable eigenvalue tail, proving trace-norm continuity of \(e^{-\beta(H+U_\xi(z))}\) and of its normalized state.

For each fixed label, (21) and the centered pin-square inequalities also bound the second moment of any fixed source direction \(G=N^2\operatorname{tr}(\dot S Q)+\dot uF+\dot hV\), uniformly on the compact larger band. Its bound may contain \(v_s^2\); no sum of that bound over labels is taken. Truncate the spectral observable \(G\) at \(|G|\le L\). Trace-norm continuity controls the bounded part, and the fixed-label second moment bounds the absolute expectation of the remainder by \(\sup_z\langle G^2\rangle_{\Gamma_\xi(z)}/L\). Consequently \(\langle G\rangle_{\Gamma_\xi(z)}\) is continuous. Gibbs variation now sandwiches the scalar-inclusive pressure difference quotient between the two neighboring expectations of \(-\beta G\). Their continuity proves its first derivative. Finally the first-moment dominator (21), rather than the fixed-label second-moment bound, permits the countable derivative and yields
\[
D\Psi(z)[\dot S,\dot u,\dot h]
=-\beta\sum p_\xi\langle N^2\operatorname{tr}(\dot S Q)+\dot uF+\dot hV\rangle_{\Gamma_\xi(z)}.
\tag{22}
\]
The dominators in (21) justify exchanging the countable sum with this first derivative and its segment integral, with band endpoints obtained by restriction from the larger band. A countable second derivative is not used or claimed. In particular a bound for \(\sum p_\xi\langle V^2\rangle_{\Gamma_\xi(z)}\), which could require a second raw-center moment in this argument, is unnecessary.

## Finite source response

Let \(z_t=z_0+t\Delta z\) stay in the band, put \(G_\Delta=N^2\operatorname{tr}(\Delta S Q)+\Delta uF+\Delta hV\), and define
\[
\begin{gathered}
\mathcal A_\Delta=N^2\left(\frac{\|\Delta S\|^2}{g_N}+\frac{(\Delta u)^2}{\kappa_F}\right)
+\frac{w^2(\Delta h)^2}{\kappa_V},\\
c_\xi(t)=N^2[\operatorname{tr}(\Delta S C_j(S_t))+\Delta u\,c_r(u_t)]+\Delta h\,v_s(h_t),\\
e(t)=\sum p_\xi\langle G_\Delta-c_\xi(t)\rangle_{\Gamma_\xi(z_t)},
\qquad |e(t)|\le\sqrt{P_{b,N}\mathcal A_\Delta}.
\end{gathered}
\tag{23}
\]
The last inequality is weighted Cauchy–Schwarz on the three commuting centered pin observables, followed by (19). It controls a centered first moment, without squaring a raw center. The exact center drift is \(c_\xi(0)-c_\xi(t)=t\mathcal A_\Delta/2\), independent of the label. For any two parameters in the band, \(U_\xi(z_1)\le2U_\xi(z_0)+C_{N,z_0,z_1}I\), where the last constant is independent of the label. Equations (19) and (21) therefore give finite averaged cross energies of the two reference families; the heat entropy bound gives finite averaged reference entropies. This justifies the following Gibbs identities before their countable subtraction. Integrating (22) gives
\[
\begin{aligned}
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
&=\Psi(z_1)-\Psi(z_0)-D\Psi(z_0)[\Delta z]\\
&=\beta\int_0^1(e(0)-e(t))\,dt+\frac\beta4\mathcal A_\Delta\\
&\le2\beta\sqrt{P_{b,N}\mathcal A_\Delta}+\frac\beta4\mathcal A_\Delta.
\end{aligned}
\tag{24}
\]
The same bound holds in the reverse orientation. For the pure potential source this is exactly
\[
D(\mathcal P_{h_0}\Vert\mathcal P_{h_1})
\le2\beta|\Delta h|w\sqrt{P_{b,N}/\kappa_V}
+\frac{\beta(\Delta h)^2w^2}{4\kappa_V}.
\tag{25}
\]
For steps \(\|\Delta S\|\le s_G/N\), \(|\Delta u|\le s_F/N\), \(|\Delta h|\le s_V/N\), one has
\(\mathcal A_\Delta\le(s_G^2/\kappa_0+s_F^2/\kappa_F+s_V^2/\kappa_V)\sqrt N\), using \(\delta\le1/2\). Equations (19) and (24) therefore give \(O(\sqrt N)\) in either direction, including mixed source steps.

The physical first-order heat change is retained explicitly. If \(A(z)=\sum p_\xi D(\sigma_\xi\Vert\Gamma_\xi(z))\), subtracting the two finite actual Gibbs identities gives
\[
\begin{gathered}
\Psi(z_1)-\Psi(z_0)
=-\beta\left[N^2\operatorname{tr}(\Delta S\langle Q\rangle_\rho)
+\Delta u\langle F\rangle_\rho+\Delta h\langle V\rangle_\rho\right]
+A(z_1)-A(z_0),\\
-\mathcal C_N(z_0)\le A(z_1)-A(z_0)\le\mathcal C_N(z_1).
\end{gathered}
\tag{26}
\]
Preservation of the three multiplication means identifies the displayed linear term with the original Gibbs means. Its potential part is generally of order \(N\) for a step of order \(N^{-1}\); it has not been discarded. The absolute remainder is bounded by the larger endpoint record budget, not their sum. Neither (24) nor (26) is a relative-entropy triangle inequality.

## Rank scope

For fixed \(k=N-n\) and \(n\ge2\), \(1/(n^2-1)\le(k+2)^2/(3N^2)\). Consequently the complete record (18), source divergence (24), and centered physical heat remainder (26) have separate summable \(O_k(N^{-3/2})\) allowances after this normalization. The original-state budget (13) has the same summability, with an additional smaller logarithmic term. These are separate exact comparisons, not instructions to charge the same record twice.

Full physical support and parity are established for every new branch, and the full entropy statement (13) is established anew. No corner charge law, reduced-entropy transfer, canonical corner potential pin, reference separation, or reference factorization is claimed here. In particular global scalar gauge invariance alone does not imply commutation with a corner-only charge projector: the complete potential contains mixed corner and boundary terms. For example, at \(N=4,n=3\), take \(X_1=\operatorname{diag}(a,b,-a-b,0)\), \(X_2=E_{14}+E_{41}\), and the other matrices zero. Rotating only the corner matrices by a transformation interchanging the first two corner directions, while holding the boundary vector fixed, changes \(V\) when \(a^2\ne b^2\). The old Gram corner-preservation argument therefore cannot be imported on the strength of scalarity alone. A new rank interface can instead use the actual deleted-boundary representation-support theorem on the new physical branches, together with their new finite oscillator occupation, but that assembly is outside this result.

The remaining leading rank expression, full pressure and energy limits, mass removal, and specified low-temperature coefficient are not proved by these auxiliary bounds.

## Independent check

The independent [force derivation](../msg/quartic-force-check18.md) proves the gradient sign and normalization, the bounded-cutoff form convergence, mixed moment, exact heat-tail coefficient, and required temperature band. Lacia read it in full. The complete [independent review](quartic-potential-instrument-review.md), also read in full, passes all twenty-six source equations and the stated scope. Two additional focused reviews corroborate the source and domain/lattice arguments. The only requested wording precision concerned spectral projections at cutoffs outside the fixed-parameter spectrum; it was incorporated before the review froze. No unproved averaged raw potential-square moment enters the countable proof.
