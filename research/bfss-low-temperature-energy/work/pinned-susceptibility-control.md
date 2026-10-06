# Pinned susceptibility control

Fine Gaussian conditioning gives an order-one average pin energy in the genuine full physical pinned Gibbs references, with the original conditional label law retained. This bound controls quadratic Gram-source susceptibilities at order \(N^2\), including a coefficient band of width \(O(N^{-1})\). It therefore gives genuine finite-step relative-entropy remainders of order \(h^2N^2\) for these sources. For the Yukawa source, the proved second-order bound is integrated over its coefficient: the corresponding normalized remainders are summable along adjacent-rank comparisons at almost every common coefficient. The prescribed physical coefficient may be exceptional.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The [Gaussian construction](gaussian-gram-conditioning.md), [physical pinned comparison](gaussian-pinned-gibbs.md), and [fine rank transfer](fine-pinned-rank-comparison.md) are completed inputs. The actual Yukawa deletion coefficient is the completed [cross-operator calculation](../msg/pinned-cross-operator-response18.md). The [independent review](pinned-susceptibility-control-review.md) checks this complete source. Every bound below is at fixed positive mass and on a compact positive inverse-temperature interval. All original fermions and the full singlet constraint remain present.

## Fixed actual ensemble

Fix \(m,\kappa>0\), \(\beta\in I=[\beta_-,\beta_+]\Subset(0,\infty)\), and \(N\ge2\). Write \(H=T+V+M+F=H_{N,m}\), \(d=N^2-1\), and \(M=Nm^2R^2/2\). Use the complete Gaussian instrument at resolution \(\epsilon=1/N\), with its original probabilities \(p_j\), branches \(\rho_j\), and raw centers \(C_j=N^{-1}j\) in Frobenius orthonormal coordinates of \(\operatorname{Sym}_9(\mathbb R)\). These objects stay fixed throughout every parameter variation. The completed identities give
\[
\begin{gathered}
\rho=e^{-\beta H}/Z_N^s,\qquad
Q_{IJ}=N^{-1}\operatorname{Tr}(X_IX_J),\qquad
e:=\sum_jp_j\langle H\rangle_j-\langle H\rangle_\rho
=\frac{5\langle R^2\rangle_\rho}{2N}\le\frac52C_R,\\
\sum_jp_j\langle N^2\|Q-C_j\|_{\mathrm F}^2\rangle_j
\le b_0:=\frac{225}{2},\qquad
\sum_jp_j\|C_j\|^2\le2C_Q+\frac{225}{2N^2},\\
H_J<\infty,\qquad
H_J+\delta S_N\ge0,\qquad
\delta S_N:=\sum_jp_jS(\rho_j)-S(\rho).
\end{gathered}
\tag{1}
\]
Every branch of positive probability is even and physical, with finite separate form moments and the required finite entropy. Their energy, absolute Yukawa, pin, and entropy averages are finite. In particular the original energy and absolute Yukawa averages are \(O_{m,I}(d)\). No uniform bound on an individual rare branch is assumed.

## Translated pin moment

Let \(z\in\operatorname{Sym}_9(\mathbb R)\) be a fixed translation and let \(a>0\) be a pin strength. Define on the original physical Hilbert space
\[
\begin{gathered}
W_{j,z}=N^2\|Q-C_j-z\|_{\mathrm F}^2,\qquad
H_{j,a,z}=H+aW_{j,z},\\
Z_{j,a,z}=\operatorname{Tr}_{\rm phys}e^{-\beta H_{j,a,z}},\qquad
f_{j,a,z}=\log Z_{j,a,z},\qquad
\Gamma_{j,a,z}=e^{-\beta H_{j,a,z}}/Z_{j,a,z},\\
\ell_a=45\log\left(1+\sqrt{\frac{\pi}{\beta a}}\right).
\end{gathered}
\tag{2}
\]
The centers remain an entire translated lattice. Each pin is gauge invariant and nonnegative. The original positive physical form and its heat trace at \(\beta/2\) give finite reference energy, entropy, and pin moment at every fixed label. Both positive strengths used below have the same quartic form domain.

The triangle inequality in the joint classical \(L^2\) law of the original instrument gives
\[
\overline W_z:=\sum_jp_j\langle W_{j,z}\rangle_j
\le B_z:=\left(\sqrt{b_0}+N\|z\|_{\mathrm F}\right)^2.
\tag{3}
\]
The completed lattice estimate is uniform in its argument, so a constant translation leaves it unchanged. The same physical Golden–Thompson argument and countable log-sum inequality give
\[
\begin{gathered}
0<\sum_jZ_{j,a,z}\le e^{\ell_a}Z_N^s,\qquad
\sum_jp_jf_{j,a,z}\le\log Z_N^s+\ell_a-H_J,\\
\sum_jp_jf_{j,\kappa,z}
\ge\log Z_N^s+\delta S_N-\beta(e+\kappa\overline W_z).
\end{gathered}
\tag{4}
\]
The last line uses each original \(\rho_j\) as a Gibbs trial. All logarithms are absolutely summable before subtraction: the trial gives a lower bound by its integrable energy, and positive pin ordering gives the center-independent upper bound \(\log Z_N^s\). Finite \(H_J\) justifies the countable log-sum inequality with the normalized positive-pin heat law. This law need not equal \(p_j\).

Use \(\Gamma_{j,\kappa,z}\) as a finite-energy trial for strength \(\kappa/2\). Gibbs variation gives
\(\beta\kappa\langle W_{j,z}\rangle_{\Gamma_{j,\kappa,z}}/2
\le f_{j,\kappa/2,z}-f_{j,\kappa,z}\).
Subtract (4), use \(H_J+\delta S_N\ge0\), and obtain
\[
\boxed{
\sum_jp_j\langle\kappa W_{j,z}\rangle_{\Gamma_{j,\kappa,z}}
\le P_z:=\frac{2\ell_{\kappa/2}}\beta+2e+2\kappa B_z.
}
\tag{5}
\]
This proves a genuine-reference moment bound without transferring an unbounded observable from a single small relative entropy. In particular \(P_0=O_{m,I,\kappa}(1)\), and the same holds uniformly when \(N\|z\|\) is bounded.

For a real symmetric flavor matrix \(A\), put \(G_A=N^2\operatorname{tr}(AQ)\). The Kubo–Mori covariance is at most the ordinary variance, which is at most the mean square deviation from \(N^2\operatorname{tr}(A(C_j+z))\). Therefore
\[
\begin{gathered}
\sum_jp_j\operatorname{Cov}_{{\rm KM},\Gamma_{j,\kappa,z}}(G_A,G_A)
\le\frac{P_z}{\kappa}N^2\|A\|_{\mathrm F}^2,\\
\left\|\sum_jp_j\langle Q\rangle_{\Gamma_{j,\kappa,0}}
-\langle Q\rangle_\rho\right\|_{\mathrm F}
\le\frac{\sqrt{P_0/\kappa}+\sqrt{b_0}}N.
\end{gathered}
\tag{6}
\]
The second line applies Cauchy–Schwarz separately to the reference and actual deviations from the same centers and uses the original multiplication-moment identity. Thus the averaged reference radius differs from the original radius by \(O(1)\), since \(R^2=N\operatorname{tr}Q\).

## Finite Gram-source band

Fix \(b>0\) and the matrix \(A\). Introduce the linear-source Hamiltonian
\[
\begin{gathered}
K_j(h)=H+\kappa N^2\|Q-C_j\|^2+hG_A,
\qquad |h|\le b/N,\\
z(h)=-\frac{hA}{2\kappa},\qquad
s_j(h)=N^2\left[h\operatorname{tr}(AC_j)
-\frac{h^2\|A\|^2}{4\kappa}\right],\\
K_j(h)=H_{j,\kappa,z(h)}+s_j(h)I,
\qquad \widehat\Gamma_j(h)=\Gamma_{j,\kappa,z(h)}.
\end{gathered}
\tag{7}
\]
The scalar completion does not change the normalized state. It must be retained in the log partition function. Put
\[
B_b=\left(\sqrt{b_0}+\frac{b\|A\|}{2\kappa}\right)^2,
\qquad
P_b=\frac{2\ell_{\kappa/2}}\beta+2e+2\kappa B_b,
\qquad
\sup_{|h|\le b/N}\sum_jp_j
\operatorname{Cov}_{{\rm KM},\widehat\Gamma_j(h)}(G_A,G_A)
\le\frac{P_b}{\kappa}N^2\|A\|^2.
\tag{8}
\]
These constants have upper bounds independent of rank. Uniformly bounded rank-dependent matrices \(A\) are allowed with their common Frobenius bound.

Define the actual-law pressure for this linear source by
\[
\begin{aligned}
\Psi(h)&=\sum_jp_j\log\operatorname{Tr}_{\rm phys}e^{-\beta K_j(h)}\\
&=\sum_jp_j f_{j,\kappa,z(h)}
-\beta N^2h\sum_jp_j\operatorname{tr}(AC_j)
+\frac{\beta N^2h^2\|A\|^2}{4\kappa}.
\end{aligned}
\tag{9}
\]
The actual center moment makes the scalar terms summable. Only the positive translated-pin partition sum in (4) is normalized. No finiteness of the unrestricted sum of the source heat traces in (9) is needed or claimed. Its scalar weights are different, and a negative anisotropic mass in the unpinned source Hamiltonian can invalidate that separate heat-sum comparison at small rank. The fixed-law records \(\bigoplus_jp_j\widehat\Gamma_j(h)\) are normalized regardless.

Here are the derivative and domain checks. On a slightly larger band, all translations are bounded by a fixed multiple of \(1/N\). The common positive quartic pin controls the quadratic source infinitesimally in form norm. The reference energy estimate obtained from its heat trace at \(\beta/2\) and the original branch trial has a branch envelope consisting of a rank-dependent constant, \(\langle H\rangle_j\), and \(\langle W_{j,0}\rangle_j\), all with finite actual average. Together with \(\sum p_j\|C_j\|^2<\infty\), this gives a summable compact envelope for \(\langle G_A^2\rangle_{\widehat\Gamma_j(h)}\), since
\(\|Q\|^2\le2\|Q-C_j-z(h)\|^2+2\|C_j+z(h)\|^2\).
The common-form Duhamel argument therefore applies to each branch, and dominated differentiation gives
\[
\Psi'(h)=-\beta\sum_jp_j\langle G_A\rangle_{\widehat\Gamma_j(h)},
\qquad
0\le\Psi''(h)\le\frac{\beta^2P_b}{\kappa}N^2\|A\|^2.
\tag{10}
\]
In particular the pressure of the translated positive pin alone must not be used in this Bregman identity: the quadratic scalar in (9) changes its curvature.

For any \(h_0,h_1\in[-b/N,b/N]\), finite cross energies and the preceding logarithm bounds justify the exact countable Gibbs identity. Integrating (10) yields
\[
\boxed{
\begin{aligned}
\sum_jp_jD\bigl(\widehat\Gamma_j(h_0)\Vert\widehat\Gamma_j(h_1)\bigr)
&=\Psi(h_1)-\Psi(h_0)-(h_1-h_0)\Psi'(h_0)\\
&\le\frac{\beta^2P_b\|A\|^2}{2\kappa}
N^2(h_1-h_0)^2.
\end{aligned}
}
\tag{11}
\]
The same bound holds in the reverse direction and after the same prescribed physical channel is applied to each pair. These are true reference divergences, with the fixed original label law. For \(n=N-1\), any uniformly bounded choice of \(b,A\) and steps in this band gives
\[
\sum_{N\ge3}\frac1{(N-1)^2-1}
\sum_jp_jD\bigl(\widehat\Gamma_j(h_0)\Vert\widehat\Gamma_j(h_1)\bigr)
<\infty.
\tag{12}
\]
This conclusion controls the second-order Gram-source remainder. It does not discard the separate first-order heat change.

## Yukawa coefficient compact

Return to the untranslated pin \(U_j=\kappa W_{j,0}\), and vary only the Yukawa coefficient. For \(|\lambda|\le L\), with \(L\ge1\), define \(H_{j,\lambda}=T+V+M+\lambda F+U_j\), its genuine Gibbs state \(\Gamma_{j,\lambda}\), and \(f_j(\lambda)=\log Z_{j,\lambda}\). The CAR and Young estimates give
\[
\begin{gathered}
|F|\le M/2+32d/m^2,\qquad
F^2\le32NdR^2=64dM/m^2,\\
H_{j,\lambda}\ge T+V+M/2+U_j-C_Ld,
\qquad C_L=32L^2/m^2.
\end{gathered}
\tag{13}
\]
This common-form estimate is valid beyond \(|\lambda|=1\); no supersymmetric positivity is assumed there. Choose a fixed nonnegative oscillator constant \(Z_L\) bounding \(f_j(\lambda;\beta/2)/d\) from above, uniformly in the center and coefficient. With
\(E_j^0=\langle H+U_j\rangle_j\ge0\) and
\(Y_j=\langle|F|\rangle_j\), put
\[
\begin{gathered}
a_j=\left(2Z_L/\beta_-+C_L\right)d
+2E_j^0+2(L+1)Y_j,\qquad
\mathcal A_L:=\sum_jp_ja_j=O_{m,I,\kappa,L}(d),\\
\sup_{|\lambda|\le L}\langle T+V+M/2+U_j\rangle_{\Gamma_{j,\lambda}}
\le a_j,\qquad
\sup_{|\lambda|\le L}\langle F^2\rangle_{\Gamma_{j,\lambda}}
\le128da_j/m^2.
\end{gathered}
\tag{14}
\]
Indeed temperature convexity bounds the reference energy by \(2\log Z_{j,\lambda}(\beta/2)/\beta+2\langle H_{j,\lambda}\rangle_j\), and the last trial energy is at most \(E_j^0+(L+1)Y_j\). The same trial gives a summable lower envelope for \(f_j\), while the oscillator trace gives an upper envelope. Reference energies and entropies, absolute cross energies, and both derivative envelopes are consequently summable. This also controls the reference Gram second moment by the pin and the finite actual center moment.

Thus the fixed-law pressure \(g_N(\lambda)=\sum_jp_jf_j(\lambda)\) is even, convex, and \(C^2\), and dominated Duhamel differentiation gives
\[
\begin{gathered}
g_N'(\lambda)=-\beta\sum_jp_j\langle F\rangle_{\Gamma_{j,\lambda}},\qquad
g_N''(\lambda)=\beta^2\sum_jp_j\operatorname{Cov}_{{\rm KM},\Gamma_{j,\lambda}}(F,F),\\
|g_N'|\le S_Ld,\qquad 0\le g_N''\le K_Ld^2,
\qquad 0\le g_N'(\lambda)\le S_Ld\quad(0\le\lambda\le L).
\end{gathered}
\tag{15}
\]
For example one may take
\(S_L=\beta_+(\mathcal A_L/d+32/m^2)\) and
\(K_L=128\beta_+^2\mathcal A_L/(m^2d)\).
They have uniform upper bounds at fixed \(m,I,\kappa,L\). The pointwise curvature obtained here is order \(N^4\), not order \(N^2\).

## Integrated Yukawa remainder

For \(N>n\ge2\), put \(d_n=n^2-1\) and \(c=3(N-n)d_n/(Nd)\le4/9\). The completed physical compression of the actual fixed-cut Yukawa coupling is \(\mathcal C_Y|_{\rm phys}=cF|_{\rm phys}\). Deleting it at the prescribed coefficient therefore changes one to \(1-c\). More generally, for an additive step \(u>0\) with both endpoints \(\lambda,\lambda-u\in[-L,L]\), define
\[
\begin{aligned}
R_u(\lambda)
&=\sum_jp_jD(\Gamma_{j,\lambda}\Vert\Gamma_{j,\lambda-u})\\
&=g_N(\lambda-u)-g_N(\lambda)+u g_N'(\lambda)\\
&=\int_{\lambda-u}^{\lambda}(t-\lambda+u)g_N''(t)\,dt.
\end{aligned}
\tag{16}
\]
All quantities are finite before subtraction by (14)–(15). For \(0\le a-u<a<b\le L\), write \(r=b-a\), \(q=\min(u,r)\), and \(\omega(u,r)=uq-q^2/2\). Tonelli and the triangular kernel prove
\[
\boxed{
\int_a^b R_u(\lambda)\,d\lambda
\le\omega(u,r)\,[g_N'(b)-g_N'(a-u)]
\le S_Ld\,\omega(u,r)\le\frac{S_L}2u^2d.
}
\tag{17}
\]
For an interval crossing zero, replace the final slope constant by \(2S_L\). Markov's inequality gives the corresponding exceptional-set bound. There is a selected coefficient in every such window with \(R_u/d\le S_L\omega(u,r)/r\). For \(r<u\), this allowance is \(S_L(u-r/2)\), already of first-order size. The reverse divergence has the complementary triangular kernel and the same integrated bound.

At a positive nearby coefficient \(\lambda\), deleting that model's own Yukawa cross term removes \(\lambda\mathcal C_Y\); its correct remainder is
\[
\begin{gathered}
\widetilde R_c(\lambda)
=g_N((1-c)\lambda)-g_N(\lambda)+c\lambda g_N'(\lambda),\\
0\le\widetilde R_c(\lambda)\le R_{bc}(\lambda)
\quad(0<a\le\lambda\le b),\\
\int_a^b\frac{\widetilde R_c(\lambda)}{d_n}\,d\lambda
\le S_Lb^2c^2\frac d{d_n},\qquad
c^2\frac d{d_n}
=9\left(\frac{N-n}{N}\right)^2\frac{d_n}{d}.
\end{gathered}
\tag{18}
\]
Choose \(L\) to contain the fixed enlarged interval. Convexity makes the remainder increase with its step, proving the middle line. The last bound uses (17), with the signed-interval constant if required. In particular there is no comparable-rank assumption.

Consider a fixed countable rank chain \((N_\ell,n_\ell)\) with its own original coefficient-one law at each rank. One uniform constant in (18) applies on a fixed positive compact interval \(J\) near one. If
\[
\mathcal W:=\sum_\ell c_\ell^2\frac{d_{N_\ell}}{d_{n_\ell}}<\infty,
\qquad\text{then}\qquad
\boxed{
\sum_\ell\frac{\widetilde R_{c_\ell}^{(\ell)}(\lambda)}{d_{n_\ell}}
<\infty\quad\text{for almost every single common }\lambda\in J.
}
\tag{19}
\]
Tonelli proves this and bounds the \(L^1(J)\) norm of every tail by a fixed constant times the corresponding tail of \(\mathcal W\). The reverse divergences obey the same conclusion. Adjacent ranks satisfy the hypothesis because their weights are \(O(N^{-2})\). Applying any prescribed common physical channel to each pair preserves the bound. These are reference comparisons under the original fixed laws; no new conditional ensemble or lower-rank thermality is asserted at the selected coefficient.

## Physical-point boundary

At coefficient one the separate first-order heat change remains in the exact identity
\[
R_c(1)+g_N(1)-g_N(1-c)=c g_N'(1),\qquad
0\le R_c(1)\le\min\{cS_Ld,\ K_Lc^2d^2/2\}.
\tag{20}
\]
The integrated theorem neither includes that heat change in its summable remainder nor excludes one from its exceptional set.

For arbitrary coefficients write
\(D_p(u\Vert v)=\sum_jp_jD(\Gamma_{j,u}\Vert\Gamma_{j,v})\).
The exact connector identities are
\[
\begin{aligned}
D_p(u\Vert v)+D_p(v\Vert u)
&=(u-v)[g_N'(u)-g_N'(v)],\\
D_p(u\Vert w)
&=D_p(u\Vert v)+D_p(v\Vert w)
+(v-w)[g_N'(u)-g_N'(v)].
\end{aligned}
\tag{21}
\]
In particular the symmetric return from a selected \(s\) to one is bounded only by
\(\min\{2S_Ld|s-1|,K_Ld^2|s-1|^2\}\) from these estimates. The heat-logarithm change is at most \(S_Ld|s-1|\). The last term of (21) cannot be discarded by an alleged relative-entropy triangle inequality.

There is a quantitative limit to smoothing the desired remainder above one. The exact translation identity and the positive slope bound give
\[
\begin{gathered}
R_u(1)\le R_u(1+h)+hS_Ld\quad(0\le h\le r),\\
R_u(1)\le S_Ld\left[\frac{\omega(u,r)}r+\frac r2\right].
\end{gathered}
\tag{22}
\]
All arguments are taken in the controlled positive coefficient interval. The second line averages the first and uses (17). For \(r\le u\), its bracket equals \(u\); for \(r\ge u\), its minimum is also \(u\). Thus this selection-and-return estimate does not improve the physical first-order scale. Even analytic pressures with bounded normalized slopes can have curvature concentrating near one; fixed-rank analyticity alone supplies no missing uniform estimate. This observation is a boundary of the present estimates, not a BFSS counterexample.

A future complete pressure theorem could use a different return mechanism. If normalized physical pressures converged on a dense good coefficient set and had a uniform Lipschitz constant, comparing two endpoint pressures to a good coefficient at distance \(\delta\), then taking \(\delta\) to zero, would prove the Cauchy property at one. This would spend two endpoint \(O(\delta)\) allowances. The component theorem (19) does not prove convergence of the full pressure on that good set.

The new pin moment itself has a precise coefficient-change cost. Let \(\rho_\lambda\) be the unpinned full physical Gibbs state at coefficient \(\lambda\). Repeating (4) with the original coefficient-one branches gives
\[
\boxed{
\sum_jp_j\langle U_j\rangle_{\Gamma_{j,\lambda}}
\le\frac2\beta\left[\ell_{\kappa/2}
+D(\rho_1\Vert\rho_\lambda)\right]+2e+2\overline U,
\qquad \overline U=\sum_jp_j\langle U_j\rangle_j.
}
\tag{23}
\]
The extra term is exactly
\(\log Z_N(\lambda)-\log Z_N(1)+\beta(\lambda-1)\langle F\rangle_{\rho_1}\).
The unpinned version of (13)–(15) bounds it by \(O(d|\lambda-1|)\). Hence the reference squared Gram error is controlled by \(O(N^{-2}+|\lambda-1|)\); its physical-point order \(N^{-2}\) has not been proved on a fixed coefficient interval. This coefficient change is distinct from the narrow linear Gram-source band of (7).

## Actual connected criterion

The remaining Yukawa upper-susceptibility issue can be stated within the actual CAR algebra. In the prescribed convention \(F=(i/2)\psi^{\mathsf T}\mathsf M(X)\psi\), where \(\mathsf M\) is real skew and \(\operatorname{Tr}\mathsf M^{\mathsf T}\mathsf M=32NR^2\). Clifford multiplication gives
\[
\begin{aligned}
F^2&=4NR^2I+\mathcal F_4(X),\\
\mathcal F_4(X)&=-2\sum_{a<b<c<d}
\bigl(\mathsf M_{ab}\mathsf M_{cd}-\mathsf M_{ac}\mathsf M_{bd}
+\mathsf M_{ad}\mathsf M_{bc}\bigr)\psi_a\psi_b\psi_c\psi_d.
\end{aligned}
\tag{24}
\]
Identical pairs contribute \(\sum_{a<b}\mathsf M_{ab}^2/4=4NR^2\); pairs sharing one Clifford index cancel; disjoint pairs give the displayed Pfaffian signs and factor two. This is an ambient multiplication identity, hence also holds in the physical reference expectations. The bound
\(|\mathcal F_4|\le(32Nd+4N)R^2\), together with (14), makes every following term finite and summable.

Define the connected contribution with the mean subtracted separately in each reference. Then
\[
\begin{gathered}
\mathcal Q_4(\lambda)=\sum_jp_j
\left[\langle\mathcal F_4\rangle_{\Gamma_{j,\lambda}}
-\langle F\rangle_{\Gamma_{j,\lambda}}^2\right],\\
\sum_jp_j\operatorname{Cov}_{{\rm KM},\Gamma_{j,\lambda}}(F,F)
\le\sum_jp_j\operatorname{Var}_{\Gamma_{j,\lambda}}(F)
=4N\sum_jp_j\langle R^2\rangle_{\Gamma_{j,\lambda}}
+\mathcal Q_4(\lambda).
\end{gathered}
\tag{25}
\]
The scalar contraction is \(O(N^2)\) uniformly on coefficient compacts. At one, (6) even transports it from the original Gibbs state up to \(O(N)\). An extensive upper bound on \(\mathcal Q_4\) would suffice to prove the desired extensive Yukawa susceptibility. It is not necessary, since Kubo–Mori covariance can be smaller than ordinary variance. Its presently established bound is only \(O(N^4)\); Gram localization does not cancel this four-fermion term. The previously proved dilation-curvature inequality is a lower susceptibility bound and cannot be reversed.

## Scope

The proved finite-step pointwise improvement is for Gram-quadratic sources on the band \(|h|\le b/N\). The Yukawa improvement is integrated in its coefficient and gives a common almost-everywhere summability statement, with a quantified physical-point return limitation. All changes use genuine constrained full-rank references and the original actual label law. No upper Yukawa susceptibility of order \(N^2\) at coefficient one, factorization into lower-rank thermal states, complete rank-pressure estimate, full-sequence energy limit, mass-removal limit, or low-temperature coefficient is proved here.
