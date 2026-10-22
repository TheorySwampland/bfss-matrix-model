# Full fermion transport along the survivor

Date: 2026-10-23. Batch: 080. The unit [ENTRY](../ENTRY.md) was reread in full. The accepted batch-079 matrix identities and survivor estimates are used without rerunning their verification. This note proves convergence of the exact full 128-dimensional fermion evolution relative to the actual \(u=0\) comparison evolution. The conclusion concerns transport on the prescribed classical background, not a normalizable state of the BFSS Hamiltonian.

## Result

Retain the full one-particle Yukawa matrix from [batch 079](anisotropic-survivor-fermion-mixing.md):

\[
M(t)=M_0(t)+u(t)V,\qquad
M_0(t)=m(t)Q+w(t)A,\qquad m=\sqrt3e.
\tag{1}
\]

The functions \(u,w,e\) are those of one fixed accepted infinite survivor. In particular, \(M_0\) uses its actual \(w(t),e(t)\); they are not replaced by frozen or decoupled trajectories. Let

\[
i\partial_tU=MU,\qquad i\partial_tU_0=M_0U_0,
\qquad U(t_0,t_0)=U_0(t_0,t_0)=1.
\tag{2}
\]

There is a unitary matrix \(W_\infty\) such that

\[
\boxed{
W(t):=U_0(t,t_0)^\dagger U(t,t_0)\longrightarrow W_\infty
\quad\text{in operator norm}.
}
\tag{3}
\]

A parametrix through order \(m^{-2}\) proves the concrete bound

\[
\|W(t)-W_\infty\|\le C e(t)^{-3/2}.
\tag{4}
\]

The finite-order construction below continues to arbitrary order. Consequently the same unique limit satisfies, for every fixed \(p>0\),

\[
\boxed{
\|W(t)-W_\infty\|\le C_p e(t)^{-p}
\le C_p'[\log(2+t)]^{-p}
}
\tag{5}
\]

for all sufficiently late times. Constants and the starting time may depend on \(p\). No convergent infinite expansion is claimed or needed. Equation (3) is for the exact coefficient \(uV\), not a derivative at zero coupling.

The logarithmic comparison in (5) uses the accepted survivor clock \(t_n\asymp S_n^{-1}\), together with \(e_n\asymp n\) and monotonicity between adjacent sections; hence \(e(t)\asymp\log(2+t)\) on this particular orbit. A generic upper logarithmic escape bound alone would not imply that comparison.

## Block geometry

Let \(N\) be the constant projector onto the neutral color space \(\operatorname{span}\{T_3,D,S_{12},E\}\), tensored with the 16-dimensional spinor. Put \(F=1-N\), and write

\[
A_N=NAN,\qquad A_F=FAF,\qquad Q_F=FQF,
\qquad V_{FN}=FVN.
\tag{6}
\]

Both \(N\) and \(F\) have rank 64. The exact color parity and Clifford identities are

\[
NVN=FVF=0,\qquad
Q_F^2=F,\qquad \{Q_F,A_F\}=0,
\qquad A_F^2=0\ \text{or}\ 4,
\tag{7}
\]

with the two eigenvalues of \(A_F^2\) each of multiplicity 32. On the neutral block, \(A_N^2=0\) or \(8\), each of multiplicity 32. Thus \(V\) has only charged–neutral blocks. Solving one such block and taking its adjoint treats the full perturbation.

Define the covariant derivative on matrices by

\[
\mathscr D K=\partial_tK+i[M_0,K].
\tag{8}
\]

If a Hermitian matrix \(K\) satisfies

\[
\bigl(\mathscr D^2+m^2+2w^2+u^2\bigr)K=-V+R,
\tag{9}
\]

then the actual scalar equation \(u''+(m^2+2w^2+u^2)u=0\) gives the exact identity

\[
T=u'K-u\mathscr DK,
\qquad
\boxed{\mathscr DT=uV-uR.}
\tag{10}
\]

The aim is a bounded local \(K\) for which \(uR\) is integrable and \(T\) tends to zero. The following construction works on every charged–neutral component.

## Periodic mean equation

Use the exact child coordinates

\[
w=aC(\theta),\qquad C(\theta)=\operatorname{cn}(\theta\mid1/2),
\qquad a'=-u^2CC',\qquad
\theta'=2a+\frac{u^2}{a}C^2.
\tag{11}
\]

Let \(c_0=\langle C^2\rangle>0\), with angular average over one period \(4K(1/2)\). Choose the smooth periodic primitive

\[
f'(\theta)=C(\theta)/2,\qquad
f(\theta)=\frac1{\sqrt2}
\arcsin\!\left(\frac{\operatorname{sn}(\theta\mid1/2)}{\sqrt2}\right),
\qquad R_N(\theta)=e^{iA_Nf(\theta)}.
\tag{12}
\]

Its argument stays strictly inside the endpoints of the arcsine. Hence the gauge is smooth also at child turning points and zeros.

For the moment hold \(a,m\) fixed and put \(D_0=2a\partial_\theta\). Write a charged–neutral matrix as

\[
X=Z(\theta,a,m)R_N(\theta).
\tag{13}
\]

Since \(D_0R_N=iwR_NA_N\), the right neutral connection cancels exactly:

\[
\bigl(D_0+i(M_{0,F}\,\cdot-\,\cdot\,M_{0,N})\bigr)X
=\bigl(D_0Z+imQ_FZ+iwA_FZ\bigr)R_N.
\tag{14}
\]

Using \(Q_F^2=F\) and \(\{Q_F,A_F\}=0\), the frozen version of (9) becomes the exact identity

\[
\bigl(\mathscr D_0^2+m^2+2w^2\bigr)X
=\bigl(2imQ_FD_0Z+\mathcal B_aZ\bigr)R_N,
\tag{15}
\]

where

\[
\mathcal B_aZ
=D_0^2Z+2iwA_FD_0Z+i(D_0w)A_FZ
+w^2(2F-A_F^2)Z.
\tag{16}
\]

There is no expansion of the fast two-level system in (15). Its derivative term \(i(D_0w)A_F\) is retained.

For a constant matrix \(Z_0\), averaging gives

\[
\langle\mathcal B_aZ_0\rangle=\mathcal C_aZ_0,
\qquad
\boxed{
\mathcal C_a=a^2c_0(2F-A_F^2),\qquad
\mathcal C_a^{-1}=\frac{2F-A_F^2}{4a^2c_0}.
}
\tag{17}
\]

Its eigenvalues are \(+2a^2c_0\) and \(-2a^2c_0\). Both remain bounded away from zero because the accepted survivor has \(a\) in a fixed positive compact interval. Thus the averaged equation is invertible on all charged rows and all neutral columns. It requires no exclusion of high-order resonance locations or child zeros.

For additional explicitness, let \(P_0\) be the rank-32 neutral kernel projector. The neutral spectrum gives

\[
R_N^{-1}
=P_0+C^2(N-P_0)+\frac{i}{2}A_NC',
\qquad
\langle R_N^{-1}\rangle=P_0+c_0(N-P_0).
\tag{18}
\]

This is an invertible mean on the entire neutral space. In particular the construction does not remove the 32 nonzero instantaneous neutral child modes.

## Finite parametrix

Set \(G(\theta)=-V_{FN}R_N^{-1}(\theta)\). The coefficient of order zero is the constant matrix

\[
Z_0=\mathcal C_a^{-1}\langle G\rangle
=-\frac{2F-A_F^2}{4a^2c_0}
V_{FN}\bigl[P_0+c_0(N-P_0)\bigr].
\tag{19}
\]

Let \(D_0^{-1}\) mean the unique zero-mean periodic primitive of a zero-mean function. Define

\[
\begin{aligned}
\widetilde Z_1
&=D_0^{-1}\!\left[\frac1{2i}Q_F
(G-\mathcal B_aZ_0)\right],\\
z_1&=-\mathcal C_a^{-1}
\langle\mathcal B_a\widetilde Z_1\rangle,
\qquad Z_1=z_1+\widetilde Z_1,\\
Z_2&=D_0^{-1}\!\left[-\frac1{2i}Q_F\mathcal B_aZ_1\right].
\end{aligned}
\tag{20}
\]

The first primitive exists by (19). The second exists by the chosen constant \(z_1\). Therefore

\[
Z^{[2]}=Z_0+m^{-1}Z_1+m^{-2}Z_2
\quad\Longrightarrow\quad
(2imQ_FD_0+\mathcal B_a)Z^{[2]}
=G+m^{-2}\mathcal B_aZ_2.
\tag{21}
\]

Every coefficient is periodic and smooth, with all required \(a,\theta\) derivatives uniformly bounded on the fixed amplitude compact set. The construction uses only periodic integration and the inverse (17).

Put

\[
X^{[2]}=Z^{[2]}R_N,\qquad
K^{[2]}=X^{[2]}+(X^{[2]})^\dagger.
\tag{22}
\]

Here each rectangular block is embedded in the full space. The covariant operator preserves adjoints, so the same residual estimate holds in the reverse block. The result is a full Hermitian matrix with a frozen residual of order \(m^{-2}\).

For any fixed integer \(L\ge2\), this recursion continues to
\(Z^{[L]}=\sum_{j=0}^Lm^{-j}Z_j\). At step \(j\), the constant part of \(Z_j\) is chosen with \(\mathcal C_a^{-1}\) to make \(\langle\mathcal B_aZ_j\rangle=0\), then its successor is obtained by a zero-mean periodic primitive. The last coefficient can have zero mean. The remaining frozen defect is exactly \(m^{-L}\mathcal B_aZ_L\). This is a finite algebraic construction for each chosen \(L\).

## Actual drift estimate

All subsequent derivatives are along the actual survivor. On a complete late flight \([t_n,t_{n+1}]\), the accepted [uniform flight and critical-window estimates](anisotropic-survivor-fermion-mixing.md#actual-survivor-integral) give

\[
\begin{gathered}
m\asymp n,\qquad 0<m'\le CS_n,
\qquad t_{n+1}-t_n\le C/S_n,\\
|u|+|u'|/m\le CS_n/\sqrt n,
\qquad S_n\asymp e^{-2\pi n}.
\end{gathered}
\tag{23}
\]

Set \(\eta=\theta'-2a=u^2C^2/a\). Then

\[
a',\eta=O(u^2),\qquad
a'',\eta'=O(|uu'|+u^2),\qquad
m''=-6mu^2.
\tag{24}
\]

For \(K=K^{[L]}(a,\theta,m)\), its actual derivative differs from its frozen derivative by

\[
\delta K=a'K_a+\eta K_\theta+m'K_m.
\tag{25}
\]

The finite expansion has bounded \(a,\theta\) derivatives, \(K_m=O(m^{-2})\), and \(K_{mm}=O(m^{-3})\). The exact identity \(w'=2a^2C'\) gives \(M_0'-D_0M_0=m'Q\); no separate child-derivative discrepancy remains. Consequently

\[
(\mathscr D^2-\mathscr D_0^2)K
=(\partial_t^2-D_0^2)K
+2i[M_0,\delta K]+i[m'Q,K].
\tag{26}
\]

The ordinary second-derivative difference in (26) consists of the terms from differentiating (25): coefficients \(a'',2a'+\eta',m''\), the differences of quadratic velocities, and their mixed products. Using (24) and the derivative bounds therefore gives the full actual residual in (9):

\[
\begin{aligned}
\|R^{[L]}\|
&\le C_L\left[m^{-L}+mu^2+|uu'|
+|m'|+\frac{(m')^2}{m^3}\right]\\
&\le C_L(n^{-L}+S_n).
\end{aligned}
\tag{27}
\]

The additional \(u^2K\) in (9) is included in this estimate. In particular, rapid transverse oscillation is accounted for by \(|uu'|\); it is not discarded under a slow-variation assumption.

The same bounds give

\[
\|K^{[L]}\|\le C_L,\qquad
\|\mathscr DK^{[L]}\|\le C_Lm,\qquad
\|T^{[L]}\|\le C_LS_n\sqrt n\longrightarrow0.
\tag{28}
\]

Thus (10) is an actual-time identity with a controlled full matrix remainder, uniformly through all child zeros and critical windows.

## Exact unitary comparison

In the interaction picture define

\[
\mathcal A=uU_0^\dagger VU_0,\qquad
\mathcal T=U_0^\dagger T^{[L]}U_0,\qquad
\mathcal E=uU_0^\dagger R^{[L]}U_0.
\tag{29}
\]

Then \(iW'=\mathcal AW\), and (10) becomes

\[
\mathcal T'=\mathcal A-\mathcal E.
\tag{30}
\]

The two required budgets follow directly from (23), (27), and (28):

\[
\begin{aligned}
\int_{t_n}^{t_{n+1}}\|\mathcal E\|\,dt
&\le C_L\left(n^{-L-1/2}+S_n/\sqrt n\right),\\
\int_{t_n}^{t_{n+1}}\|\mathcal A\|\,\|\mathcal T\|\,dt
&\le C_LS_n.
\end{aligned}
\tag{31}
\]

Both series converge. Use the exact unitary change

\[
W=e^{-i\mathcal T}Z.
\tag{32}
\]

Writing \(\operatorname{Ad}_{e^{is\mathcal T}}B
=e^{is\mathcal T}Be^{-is\mathcal T}\), its equation is

\[
iZ'=H_ZZ,\qquad
H_Z=
\operatorname{Ad}_{e^{i\mathcal T}}\mathcal A
-\int_0^1\operatorname{Ad}_{e^{is\mathcal T}}\mathcal A\,ds
+\int_0^1\operatorname{Ad}_{e^{is\mathcal T}}\mathcal E\,ds.
\tag{33}
\]

This is Hermitian and satisfies

\[
\|H_Z\|\le2\|\mathcal T\|\,\|\mathcal A\|+\|\mathcal E\|.
\tag{34}
\]

Hence \(H_Z\) is integrable. Since \(Z\) is unitary, its integral equation makes it Cauchy in operator norm and its limit \(Z_\infty\) is unitary. Equation (28) then gives \(W_\infty=Z_\infty\). Moreover,

\[
\begin{aligned}
\|W(t)-W_\infty\|
&\le\|\mathcal T(t)\|
+\int_t^\infty\|H_Z(s)\|\,ds\\
&\le C_L\bigl(n^{1/2-L}+S_n\sqrt n\bigr)
\quad(t_n\le t\le t_{n+1}).
\end{aligned}
\tag{35}
\]

Taking \(L=2\) proves (3)–(4). Repeating the finite construction for any fixed larger \(L\) gives (5); uniqueness of the limit of the original \(W(t)\) identifies all these limits. This argument controls the exact evolution without a Dyson-series truncation.

As a consequence, the full first-order interaction generator also has a convergent primitive:

\[
\int_t^\infty\mathcal A(s)\,ds
=-\mathcal T(t)+\int_t^\infty\mathcal E(s)\,ds
=O_L\bigl(n^{1/2-L}+S_n\sqrt n\bigr).
\tag{36}
\]

This extends the selected scalar integral of batch 079 to every entry of the full interaction matrix.

In particular, already with \(L=2\),

\[
\int_{t_N}^{\infty}|u(t)|
\left\|\int_t^{\infty}\mathcal A(s)\,ds\right\|dt<\infty,
\tag{36a}
\]

since its flight contributions are \(O(n^{-2})\) plus an exponentially summable term. Thus the full matrix primitive satisfies the proposed weighted budget as well as the stronger local normal-form argument above.

## Majorana and physical scope

In a real BFSS Clifford representation with an orthonormal Hermitian color basis, \(M,M_0,V\) are purely imaginary Hermitian matrices. Thus \(U,U_0,W\) are real orthogonal matrices of determinant one. The covariant equation preserves this real form, and the constructed Hermitian \(K\) can be projected onto it without changing its source or remainder bound. Therefore

\[
W_\infty\in\operatorname{SO}(128).
\tag{37}
\]

The continuous lifts generated by the original quadratic Majorana Hamiltonians consequently give a convergent relative \(\operatorname{Spin}(128)\) evolution on the finite fermion Fock space of dimension \(2^{64}\), using one common one-particle convention for the original and comparison evolutions. The proof also holds under the simultaneous opposite sign convention. No independently added scalar Hamiltonian shift is included in that assertion. Convergence also follows directly by lifting the integrable local normal form (32)–(34).

For every constant sector projector \(P\) commuting with \(A,Q\), the exact probability has a limit:

\[
\|PU(t,t_0)\psi\|^2
=\|PW(t)\psi\|^2
\longrightarrow\|PW_\infty\psi\|^2.
\tag{38}
\]

This includes the neutral and charged sectors and the exact \(\pm m\) branch projectors. Their limiting probabilities need not vanish, and \(W_\infty\) need not preserve an instantaneous fast vacuum. A common time-dependent gauge frame changes the relative comparison only by conjugation at the fixed initial time, so its convergence is not a gauge-frame artifact.

The theorem treats all fermionic components along the classical survivor and removes the remaining Yukawa-transport criterion from this finite-dimensional problem. It does not construct a gauge-singlet state of the full quantum BFSS model. Bosonic normal spreading, the interacting Gauss constraint, and the spectral question still require their own analysis.
