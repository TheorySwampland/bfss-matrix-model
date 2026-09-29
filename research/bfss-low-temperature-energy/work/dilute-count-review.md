# Dilute count review

This independent audit checks the isolated active-block Gaussian energy, fermion-singlet count, and the variational consequence of a proposed embedding into the full \(SU(N)\) singlet Hilbert space. The [entry](../ENTRY.md), [problem](../input/problem.md), [Gibbs trial](gibbs-trial.md), and [Gibbs review](gibbs-review.md) fix the conventions. The isolated-block calculation and its optimization pass. The embedding estimate is a separate premise, not proved by this note.

## Active block

Let \(2\le k\le N\), \(d_k=k^2-1\), and retain the ambient kinetic coefficient \(1/(2N)\) and quartic coefficient \(N/4\) on the nine traceless Hermitian \(k\times k\) matrices \(Y_I\). For the normalized spatial Gaussian

\[
\phi_{N,\omega}(Y)=C\exp\!\left[-\frac{N\omega}{2}\sum_I\operatorname{Tr}Y_I^2\right],
\qquad \omega>0,
\]

each real orthonormal matrix coordinate has variance \(c=(2N\omega)^{-1}\). Its kinetic expectation is \(9d_k\omega/4\). For two independent such matrices,

\[
\mathbb E\|[Y_I,Y_J]\|_{\rm HS}^2=2c^2k d_k
=\frac{k d_k}{2N^2\omega^2},\qquad I\ne J.
\]

There are \(9\cdot8=72\) ordered unequal pairs, so the quartic expectation is \(9k d_k/(N\omega^2)\). Consequently the exact compression onto

\[
\phi_{N,\omega}\otimes\mathcal F_{s,k},\qquad
\mathcal F_{s,k}=\left[\bigwedge(\mathbb C^8\otimes\mathfrak{sl}_k\mathbb C)\right]^{SU(k)},
\]

is scalar, with value

\[
E^{\rm act}_{N,k,m}(\omega)
=d_k\left[\frac94\left(\omega+\frac{m^2}{\omega}\right)
+\frac{9k}{N\omega^2}\right].
\tag{1}
\]

The Yukawa compression vanishes as an operator on the entire fermion-singlet space: every fermionic matrix element is multiplied by a centered, odd spatial integral. This is stronger than a vanishing trace mean. At zero mass, (1) is minimized by

\[
\omega=2(k/N)^{1/3},\qquad
E^{\rm act}_{N,k,0}=\frac{27}{4}d_k(k/N)^{1/3}.
\tag{2}
\]

For \(k=\lfloor fN\rfloor\), fixed \(0<f\le1\), the limiting energy density is \((27/4)f^{7/3}\). At the same frequency the active scalar-regulator contribution, divided by \(N^2\), tends to \((9/8)m^2f^{5/3}\). These are isolated-block statements; spectator, separation, gauge-coordinate, and cross-block terms need their own bound.

## Fermion count

The finite-rank inequality already proved in the Gibbs note is

\[
\log M_k\ge\frac74 k(k-1)+8(k-1)\log2
-k(1-\log2)-\log k!,\qquad M_k=\dim\mathcal F_{s,k}.
\tag{3}
\]

Its leading coefficient is \(7/4\): the independent angle density \((1+\cos\theta)/(2\pi)\) has the logarithmic pair averages \(I_-=-1/4\), \(I_+=1/4\), and the Weyl-integral pair coefficient is \(I_-+8I_+=7/4\). The Cartan, density-change, and factorial terms are \(o(k^2)\). Therefore

\[
\liminf_{N\to\infty}\frac{\log M_{\lfloor fN\rfloor}}{N^2}
\ge\frac74f^2.
\tag{4}
\]

No claim uniform in \(f\downarrow0\) is required when temperature is taken to zero only after the planar and regulator limits: for each fixed inverse temperature, the optimizing \(f\) below is fixed and positive.

## Embedding premise

To transfer (1)–(4) to the full problem, a sufficient assertion is an injective map

\[
J:\mathcal F_{s,k}\longrightarrow\mathcal Q(H_{N,m})\cap\mathcal H_{N}^{SU(N)}
\]

whose Gram and form matrices obey

\[
G=J^*J>0,\qquad K=J^*H_{N,m}J\le E_{N,k,m}\,G.
\tag{5}
\]

The inequality must hold as a quadratic-form inequality for every linear combination of the \(M_k\) fermionic states. A bound on a chosen basis's average or on the trace of \(K\) alone does not establish (5). For compact resolvent at \(m>0\), (5) and min-max give at least \(M_k\) eigenvalues at or below \(E_{N,k,m}\). Positivity of the full Hamiltonian gives the interval \([0,E_{N,k,m}]\).

There is no extra entropy penalty for a nonorthogonal embedding if (5) is available. The orthogonal projector onto its image is

\[
P_J=JG^{-1}J^*,\qquad \rho_J=P_J/M_k,
\]

and it has exactly \(S(\rho_J)=\log M_k\) and \(\operatorname{Tr}(H_{N,m}\rho_J)\le E_{N,k,m}\). No condition-number bound is needed for these conclusions. Such a bound is needed only if the proof controls a different unorthogonalized mixture, or bounds \(K\) relative to the coordinate identity instead of \(G\). For example, \(G\ge(1-\varepsilon)1\) and \(K\le E1\) imply the weaker energy bound \(E/(1-\varepsilon)\).

Suppose an embedding establishes

\[
\limsup_{m\downarrow0}\limsup_{N\to\infty}
\frac{E_{N,\lfloor fN\rfloor,m}}{N^2}
\le a f^{7/3},\qquad a=27/4,
\tag{6}
\]

for each fixed \(f\in(0,1)\), with (5) at every relevant positive mass. Then for each \(u>a f^{7/3}\), the ordered lower spectral-count exponent is at least \((7/4)f^2\). The strict inequality leaves room for mass and embedding errors. Taking the supremum over \(f<(u/a)^{3/7}\) removes this slack in the exponent and gives

\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,N^2u]}(H_{N,m})
\ge\frac74\min\!\left\{1,(u/a)^{6/7}\right\},\qquad u>0.
\tag{7}
\]

Equation (7) is conditional on (5)–(6). It does not assert existence of either limit.

## Pressure optimization

For \(p_{N,m}(\beta)=N^{-2}\log\operatorname{Tr}_{\rm singlet}e^{-\beta H_{N,m}}\), the same embedding premise implies

\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
\ge\sup_{0<f\le1}\left\{s f^2-\beta a f^{7/3}\right\},
\qquad s=7/4,\quad a=27/4.
\tag{8}
\]

The endpoint \(f=1\) can be obtained as \(f\uparrow1\), so (8) does not require a separate embedding at that endpoint. For \(\beta\ge2/9\), the maximizing fraction and value are

\[
f_*^{1/3}=\frac{6s}{7\beta a}=\frac2{9\beta},
\qquad
s f_*^2-\beta a f_*^{7/3}
=\frac{s}{7}f_*^2
=\boxed{\frac{16}{531441}\,\beta^{-6}}.
\tag{9}
\]

For \(0<\beta\le2/9\), the constrained maximum is at \(f=1\), with value \(7/4-(27/4)\beta\). The two expressions agree at \(\beta=2/9\). There is no additional factor from spectral counting or entropy once the uniform form inequality (5) has been proved.

The pressure consequence (9) is compatible with a larger low-temperature pressure of order \(\beta^{-9/5}\), as suggested by energy proportional to \(t^{14/5}\). Thus (9) alone neither disproves the proposed coefficient nor proves a thermal limit.

## Draft check

After the preceding calculation, the proposed [dilute-block construction](dilute-block.md) became available. Its equations (7)–(8) agree with (1)–(2) above. Its equations (26)–(31) also have the correct Gaussian coefficients:

* Eight complex cross oscillators per color pair give kinetic energy \(4knR\), longitudinal quadratic energy \((4/R)\sum_{ij}\delta_{ij}^2\), and polarized fermion energy \(-8knr\). Their sum is the stated mismatch square plus the two block-radius terms.
* For a fixed block-diagonal transverse matrix, its commutator with the cross Gaussian has squared norm expectation \([n\operatorname{Tr}A^2+k\operatorname{Tr}B^2+Nq^2]/(NR)\). Fourteen appearances of each of the eight transverse block matrices in the ordered-pair sum give the stated factor \(14/R\).
* For two independent purely cross matrices with complex-entry variance \(c=(2NR)^{-1}\), the commutator norm expectation is \(2knN c^2=kn/(2NR^2)\). Multiplication by \(56N/4\) gives \(7kn/R^2\).

The stated common active cutoff preserves the parity cancellation in every fermionic matrix element. The active fermionic vector otherwise enters the displayed energy estimate through the angular fermion charge, which the draft bounds on the entire fermion space by a Casimir operator inequality. Hence those parts of the argument are uniform over all linear combinations of active fermion labels, rather than only over a selected basis. If the draft's geometric isometry and remaining spectator estimates pass their separate review, its displayed uniform bound entails the claimed spectral count and pressure without any extra threshold factor or entropy loss.
