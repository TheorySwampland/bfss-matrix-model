# Adjacent rank charged trace

The actual adjoint multiplicity trace at rank \(n\) is bounded above by the full singlet trace at rank \(n+1\), with a subquadratic error at every fixed positive mass and temperature. Together with the existing CAR comparison in the other direction, this proves equality of their normalized logarithms outside a set of ranks of natural density zero. A full singlet pressure limit would imply equality along the entire rank sequence.

The [entry](../ENTRY.md) was reread in full. The physical recovery construction is the accepted [moment screen recovery](../../bfss-low-temperature-energy/work/moment-screen-recovery.md), used with exactly one added color. The new application starts from the actual adjoint Gibbs state rather than a charged marginal obtained by deleting colors. All original bosons, fermions, and interaction terms remain in the two Hamiltonians. The result does not compare the two Gibbs energies or establish the singlet pressure limit.

## Trace convention

Fix \(m>0\), let \(I\Subset(0,\infty)\) be a compact inverse-temperature interval, and put \(d_n=n^2-1\). Decompose the ambient rank-\(n\) Hilbert space and Hamiltonian as

\[
\mathcal H_n=\bigoplus_\lambda V_\lambda\otimes A_{\lambda,n},
\qquad
H_{n,m}=\bigoplus_\lambda 1_{V_\lambda}\otimes h_{\lambda,n,m}.
\tag{1}
\]

Write

\[
z_{{\rm ad},n}(\beta,m)=\operatorname{Tr}_{A_{{\rm ad},n}}e^{-\beta h_{{\rm ad},n,m}},
\qquad
Z^s_n(\beta,m)=\operatorname{Tr}_{A_{0,n}}e^{-\beta h_{0,n,m}}.
\tag{2}
\]

In particular, \(z_{{\rm ad},n}\) omits the representation dimension \(d_n\). Both ranks use their prescribed coupling, respectively \(1/n\) and \(1/(n+1)\), and exactly the same \(m,\beta\).

There is a constant \(C_{m,I}<\infty\), independent of \(n\) and \(\beta\in I\), such that for every sufficiently large \(n\),

\[
\boxed{
\log Z^s_n-C_{m,I}
\le\log z_{{\rm ad},n}
\le\log Z^s_{n+1}
+C_{m,I}n^{13/7}+\log(256n).
}
\tag{3}
\]

The upper inequality is the new result. The lower inequality follows from the already proved [CAR thermal comparison](charged-creation-comparison.md#useful-thermal-comparison-in-the-opposite-direction), with a uniform fixed-mass Yukawa moment as established below.

## Actual charged thermal input

Let \(\gamma_{{\rm ad},n}=e^{-\beta h_{{\rm ad},n,m}}/z_{{\rm ad},n}\), and use its invariant realization

\[
\rho_n=\frac{1_{V_{\rm ad}}}{d_n}\otimes\gamma_{{\rm ad},n}.
\tag{4}
\]

Then

\[
S(\rho_n)-\beta\operatorname{Tr}(\rho_nH_{n,m})
=\log d_n+\log z_{{\rm ad},n}.
\tag{5}
\]

The ambient spin-traced supercharge identity proves \(H_{n,m}\ge (nm^2/2)R^2\ge0\) before imposing Gauss' law, where \(R^2=\sum_I\operatorname{Tr}X_I^2\). The [ambient oscillator bound](../../bfss-low-temperature-energy/work/operator-audit.md#confinement-estimate) gives a heat-trace upper bound \(\exp(C_{m,I}n^2)\).

There is also a uniform lower bound for the multiplicity trace. Tensor the invariant frequency-two bosonic Gaussian with a normalized vector in one adjoint copy of the fermion module. Such a copy is supplied by the one-fermion subspace of any complex adjoint species. The bosonic kinetic, quartic, and mass expectations are the same as for the singlet Gaussian trial, while the Yukawa expectation vanishes by bosonic parity. Thus a multiplicity-space trial vector has energy

\[
d_n e_0(m),\qquad e_0(m)=\frac{27}{4}+\frac{9m^2}{8},
\]

and scalar spectral Jensen gives

\[
z_{{\rm ad},n}\ge e^{-\beta d_ne_0(m)}.
\tag{6}
\]

Consequently, uniformly on every compact positive inverse-temperature interval,

\[
|\log z_{{\rm ad},n}|\le Cn^2,
\qquad
\operatorname{Tr}(\rho_nH_{n,m})\le Cn^2,
\qquad
\operatorname{Tr}(\rho_nH_{n,m}^2)\le Cn^4.
\tag{7}
\]

For example, comparing the heat traces at \(\beta\) and \(\beta/2\) bounds the spectral tail by \(\min\{1,e^{(C-\beta u/2)n^2}\}\) at energy \(un^2\), which proves the moment statements by integration. This uses the charged Gibbs state itself.

The accepted [radial core argument](../../bfss-low-temperature-energy/work/radial-core-reduction.md#matrix-heat-domination) now applies in this isotypic sector. Indeed, its projection commutes with \(H_{n,m}\), so the localized numerator is bounded by the ambient matrix heat kernel; (6) supplies its denominator. The factor \(d_n\) in the full isotypic partition function only improves this upper bound. The same Gaussian Chernoff estimate therefore supplies \(K,\gamma>0\), depending only on \(m,I\), such that

\[
\operatorname{Tr}\bigl(\rho_n\mathbf1_{\{R^2\ge Kn\}}\bigr)
\le e^{-\gamma n^2}.
\tag{8}
\]

Choose the invariant radial IMS pair from that argument, and write

\[
u=\operatorname{Tr}(\rho_n\chi_{\rm o}^2),\qquad
\widehat\rho_n=\frac{\chi_{\rm c}\rho_n\chi_{\rm c}}{1-u},\qquad
w=\operatorname{Tr}(\rho_nW_{\rm IMS}).
\tag{9}
\]

The interior cutoff is supported on \(R^2<2Kn\). Its derivatives are supported in the tail annulus, so \(u\le e^{-\gamma n^2}\) and \(w\le Cn^{-2}e^{-\gamma n^2}\). The localized state remains entirely in the adjoint isotypic sector and invariant under \(SU(n)\). Positivity and IMS give

\[
\operatorname{Tr}(\widehat\rho_nH_{n,m})
\le\frac{\operatorname{Tr}(\rho_nH_{n,m})+w}{1-u}
\le Cn^2.
\tag{10}
\]

Let \(\mathcal F_n(\tau)=S(\tau)-\beta\operatorname{Tr}(\tau H_{n,m})\). The binary entropy localization argument is entirely internal to this isotypic space. The exterior conditional state has free entropy at most \(\log(d_nz_{{\rm ad},n})\), by the isotypic Gibbs variational principle. Hence

\[
\mathcal F_n(\widehat\rho_n)
\ge\log(d_nz_{{\rm ad},n})
-\frac{h(u)+\beta w}{1-u}
\ge\log(d_nz_{{\rm ad},n})-Cn^2e^{-\gamma' n^2}.
\tag{11}
\]

Here \(h\) is binary entropy and \(0<\gamma'<\gamma\) can be fixed. This step uses an actual localized Gibbs state; it does not replace it by the Gibbs state of a different Dirichlet Hamiltonian. Finite entropy and the required form domains follow from the same oscillator and Lipschitz-cutoff estimates as in the accepted radial argument.

## One added color

Apply the moment recovery theorem to \(\widehat\rho_n\), with spectator rank \(q=1\). The sole charge has highest weight

\[
\lambda=(1,0,\ldots,0,-1),\qquad
C_\lambda=2n,\qquad L_\lambda=\sum_i(|\lambda_i|-8)_+=0.
\tag{12}
\]

Its clipping shape condition is automatic, and \(9q\le n\) holds for \(n\ge9\). The theorem's moment parameter and small parameter are exactly

\[
\mathfrak B=1+\frac{C_\lambda}{nq^2}=3,
\qquad
z_b=\frac qn\mathfrak B^2=\frac9n.
\tag{13}
\]

The state in (9) satisfies all remaining hypotheses by (10) and its radial support. The theorem consequently constructs one actual rank-\(n+1\) singlet density \(\sigma_n\) obeying

\[
\begin{aligned}
\operatorname{Tr}(\sigma_nH_{n+1,m})
&\le\operatorname{Tr}(\widehat\rho_nH_{n,m})+Cn^{13/7},\\
S(\sigma_n)&\ge S(\widehat\rho_n)-\log d_n-\log(256n).
\end{aligned}
\tag{14}
\]

The construction retains the original corner Yukawa term exactly as a multiplication observable and controls the complete added interaction and physical orbit kinetic form. In particular, no comparison with a quadratic surrogate is inserted in (14). For \(q=1\), the spectator adjoint-gap condition of the theorem is vacuous; its cross normal and relative-center construction still applies.

The representation entropy in (14) cancels precisely the \(\log d_n\) in (11). The rank-\(n+1\) singlet variational principle therefore gives

\[
\begin{aligned}
\log Z^s_{n+1}
&\ge\mathcal F_{n+1}(\sigma_n)\\
&\ge\log z_{{\rm ad},n}
-Cn^{13/7}-\log(256n)-Cn^2e^{-\gamma'n^2},
\end{aligned}
\tag{15}
\]

which proves the upper inequality in (3).

For the lower inequality, the exact CAR result is

\[
\log z_{{\rm ad},n}\ge\log Z^s_n
+\frac{\beta}{4d_n}\langle F\rangle_{s,n}.
\tag{16}
\]

The fermion norm estimate and the mass form imply

\[
|F(X)|\le\frac{nm^2}{4}R^2+\frac{32d_n}{m^2},
\qquad
|\langle F\rangle_{s,n}|
\le\frac12\langle H_{n,m}\rangle_{s,n}+\frac{32d_n}{m^2}
\le C_{m,I}n^2.
\tag{17}
\]

The last singlet energy bound is the accepted fixed-mass thermal estimate. Equations (16)–(17) complete (3).

## Rank consequence

Define the normalized logarithms

\[
p_n=n^{-2}\log Z^s_n,
\qquad a_n=n^{-2}\log z_{{\rm ad},n},
\qquad D_n=a_n-p_n.
\tag{18}
\]

The fixed-mass bounds give \(|p_n|\le C\). Equation (3) implies

\[
-Cn^{-2}\le D_n
\le p_{n+1}-p_n+Cn^{-1/7},
\tag{19}
\]

where the harmless rank normalization term \((2/n+1/n^2)p_{n+1}\) and \(\log(256n)/n^2\) were absorbed into the displayed error. Since \((D_n)_+\le D_n+Cn^{-2}\), summing (19) over one dyadic block telescopes:

\[
\boxed{
\frac1N\sum_{n=N}^{2N-1}(D_n)_+
\le C_{m,I}N^{-1/7}.
}
\tag{20}
\]

The constants are uniform for \(\beta\in I\), but the exceptional set below is asserted for each fixed \(\beta\); taking a supremum in \(\beta\) before the sum would destroy the telescoping argument.

At a fixed \(\beta\), declare a rank exceptional if \(D_n>n^{-1/14}\). Equation (20) shows that at most \(CN^{13/14}\) ranks in \([N,2N)\) are exceptional. Summing over dyadic blocks proves natural density zero for their union. Outside this set,

\[
\boxed{
-Cn^{-2}\le
\frac1{n^2}\log\frac{z_{{\rm ad},n}}{Z^s_n}
\le n^{-1/14}.
}
\tag{21}
\]

The same limit holds after putting \(d_nZ^s_n\) in the denominator, because \(\log d_n=o(n^2)\). This is an unconditional density-one conclusion for the actual interacting traces.

The two sequences also have exactly the same upper and lower rank envelopes, without a convergence assumption:

\[
\boxed{
\limsup_{n\to\infty}a_n=\limsup_{n\to\infty}p_n,
\qquad
\liminf_{n\to\infty}a_n=\liminf_{n\to\infty}p_n.
}
\tag{21a}
\]

Indeed, (3) sandwiches \(a_n\) between \(p_n-o(1)\) and \(p_{n+1}+o(1)\), and shifting a bounded sequence by one does not change either envelope.

If the full singlet pressure converges at the fixed \(m,\beta\), then (3) directly gives

\[
p_n\longrightarrow p
\quad\Longrightarrow\quad
a_n\longrightarrow p,
\qquad
\frac1{n^2}\log\frac{z_{{\rm ad},n}}{d_nZ^s_n}\longrightarrow0.
\tag{22}
\]

It is enough for this conclusion to assume the weaker adjacent-rank regularity \(p_{n+1}-p_n\to0\). Neither property is proved here. Density-one convergence in (21) cannot replace an all-rank upper limit in the original screening problem, and pressure comparison alone does not compare the thermal energies.

## Other bounded fermion charge

The same proof applies uniformly to a family of representations \(\lambda_n\) occurring in the actual fermion module, provided there are fixed \(q_0,A<\infty\) such that

\[
\max_i|\lambda_{n,i}|\le8q_0,
\qquad C_{\lambda_n}\le An.
\tag{23}
\]

The Gaussian fermion trial again gives (6), independently of the particular representation. With \(q=q_0\), the clipped degree vanishes, the shape condition is automatic, and \(\mathfrak B\le1+A/q_0^2\). Recovery therefore gives

\[
\boxed{
\log z_{\lambda_n,n}
\le\log Z^s_{n+q_0}+C_{m,I,A,q_0}n^{13/7}
+\log(256n/q_0).
}
\tag{24}
\]

No analogous lower comparison is asserted for an arbitrary family in (23). The adjoint case has that additional CAR input, which is what permits the two-sided and density-one conclusions above. The constants throughout retain their dependence on the fixed positive regulator; no mass-uniform estimate or dilute-charge-density bound is claimed.
