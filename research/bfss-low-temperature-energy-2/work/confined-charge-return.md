# Confined charge return

A finite-carrier Majorana channel can remain entirely inside the singlet and adjoint multiplicity spaces. Its operator algebra acts irreducibly on that confined space, by a matrix-concomitant argument. Singlet detection therefore succeeds eventually from every input at fixed rank. For the adjoint state obtained by conditioning a maximally mixed singlet on its first exit, the mean recovery time is at most \(9n^2/8-1\).

The channel has seventeen Hermitian Kraus operators, is unital and self-adjoint, and is gauge compatible and Spin(9) covariant. Its full effective-energy drift is bounded by a constant times \(n\) per step. A sufficiently short recovery-time bound for the actual full-\(C\) adjoint Gibbs state remains unproved.

The [entry](../ENTRY.md) was reread in full. The channel was proposed in the parent branch; the normalization below includes its corrected current sign. The reachability proof uses matrix invariant theory in addition to the full Clifford algebra. The full-gamma branch supplied the spectral-band commutator argument below. The [half-module fusion recovery](half-module-fusion-recovery.md) supplies a separate deterministic \(C_+\)-compatible map, while [Majorana singlet return](majorana-singlet-return.md) gives the stopping-time accounting used below.

## Confined space and current

Set \(d=n^2-1\), \(n\ge2\), and let

\[
\mathcal F=\Lambda(\mathbb C^8\otimes\mathfrak{sl}_n\mathbb C),
\qquad
V=\mathbb C^n,
\qquad
\mathcal K=(\mathcal F\otimes\operatorname{End}V)^{SU(n)}.
\tag{1}
\]

Since \(\operatorname{End}V=\mathbf1\oplus\mathrm{ad}\),

\[
\mathcal K\simeq A_0\oplus A_{\rm ad}.
\]

Write \(P_0,P_{\rm ad}\) for these two projectors, and \(m_0,m_{\rm ad}\) for their ranks.

Choose Hermitian generators with

\[
\operatorname{Tr}(t_at_b)=\delta_{ab},
\qquad
[t_a,t_b]=if_{abc}t_c,
\qquad
\sum_at_a^2=c_fI,
\qquad c_f=\frac dn.
\tag{2}
\]

On the matrix carrier, let \(L_aM=t_aM\), \(\overline R_aM=-Mt_a\), and \(R_a=L_a+\overline R_a\). The fermions satisfy \(\{\psi_{\alpha a},\psi_{\beta b}\}=\delta_{\alpha\beta}\delta_{ab}\). Fix the current convention

\[
F_c=-\frac i2\sum_{\alpha,a,b}
f_{cab}\psi_{\alpha a}\psi_{\alpha b},
\qquad
[F_c,\psi_{\alpha d}]=if_{cda}\psi_{\alpha a}.
\tag{3}
\]

Define the sixteen Hermitian invariant operators

\[
Q_\alpha=\sum_a\psi_{\alpha a}\otimes L_a.
\tag{4}
\]

The two adjoint transformations in (4) cancel, so \([F_c+R_c,Q_\alpha]=0\), and every \(Q_\alpha\) preserves \(\mathcal K\).

Direct CAR multiplication gives

\[
Q_\alpha^2
=\frac{c_f}{2}I-F_{\alpha}\cdot L.
\tag{5}
\]

On \(\mathcal K\), Gauss' law is \(F+R=0\). Since the fermion and carrier operators commute,

\[
F\cdot L=-L\cdot R=-\frac12R^2=-nP_{\rm ad}.
\]

Consequently the exact normalization is

\[
\boxed{
\sum_{\alpha=1}^{16}Q_\alpha^2
=8c_fI+nP_{\rm ad}.
}
\tag{6}
\]

The sign of the second term is positive.

## Unital channel

Put

\[
\kappa=8c_f+n=\frac{9n^2-8}{n},
\qquad
\Psi(A)=\frac1\kappa
\left[\sum_\alpha Q_\alpha A Q_\alpha+nP_0AP_0\right].
\tag{7}
\]

Equation (6) implies that \(\Psi\) is completely positive, trace preserving, unital, and Hilbert–Schmidt self-adjoint. Its Kraus operators are \(Q_\alpha/\sqrt\kappa\) and \(\sqrt{n/\kappa}\,P_0\). The sum over the complete spinor index makes it Spin(9) covariant.

A singlet vector has matrix carrier \(I/\sqrt n\). Its image under \(Q_\alpha\) is

\[
Q_\alpha(v\otimes I/\sqrt n)
=\frac1{\sqrt n}\sum_a\psi_{\alpha a}v\otimes t_a.
\]

This lies in the adjoint multiplicity summand and has squared norm \(c_f/2\). Let \(S_\alpha:A_0\to A_{\rm ad}\) be the corresponding normalized isometry. Then

\[
P_0Q_\alpha P_0=0,
\qquad
Q_\alpha P_0Q_\alpha=\frac{c_f}{2}S_\alpha S_\alpha^*,
\]

\[
\boxed{
\Psi(P_0)
=\frac n\kappa P_0
+\frac{c_f}{2\kappa}\sum_\alpha S_\alpha S_\alpha^*.
}
\tag{8}
\]

Thus the singlet self-return probability in one step is \(n/\kappa\), and its exit probability is

\[
q=\frac{8c_f}{\kappa}.
\tag{9}
\]

## Matrix-word reachability

Let \(W=\mathbb C^{16}\otimes\mathfrak{sl}_n\mathbb C\). Its complex Clifford algebra acts as the full \(\operatorname{End}\mathcal F\). Regard \(Q_\alpha\) also as the matrix \(\sum_a\psi_{\alpha a}t_a\), so a product of these matrices acts on the carrier by left multiplication.

The needed invariant-theory input is the multilinear matrix contraction theorem: invariant tensors are sums of contractions into closed trace cycles, and a tensor with one matrix output additionally has one open matrix word. This follows from permutation contractions of the balanced \(V,V^*\) tensor indices; see [Procesi, Theorems 1.1–1.3 and 2.1](https://abrochier.org/m2/Procesi.pdf). The corresponding statement with fermionic entries is also given directly in [Procesi, *Fermionic matrices and super Cayley–Hamilton algebras*, Theorem 4.3](https://arxiv.org/html/2605.22745v1#Thmtheorem4.3). Restricting each matrix input to its traceless part preserves this spanning statement. The scalar center acts trivially on these conjugation tensors, so the \(SU(n)\) and complex \(GL(n)\) invariant descriptions agree.

Apply that tensor statement after antisymmetrizing the \(W\) slots. In the exterior algebra,

\[
(\Lambda W\otimes\operatorname{End}V)^G
\]

is spanned by one open word multiplied by products of closed trace words. This step uses multilinear contractions, so it does not assume that the fermionic entries commute.

Pass to the Clifford filtration. Its associated graded algebra is \(\Lambda W\), and averaging over the compact gauge group makes passage to invariant symbols exact. Lift each open and closed word to its Clifford product. Choose the invariant factors on the right; their principal symbols have the required exterior ordering, up to the appropriate sign. Subtract the matching symbol and induct on the smaller Clifford degree. This proves the exact spanning identity

\[
\boxed{
(\operatorname{Cl}(W)\otimes\operatorname{End}V)^G
=
\operatorname{span}\left\{
Q_{\alpha_1}\cdots Q_{\alpha_k}S:
S\in\operatorname{Cl}(W)^G,\ k\ge0
\right\}.
}
\tag{10}
\]

No commutation of the lifted invariant factor \(S\) through an open word is asserted; the lower-degree correction is handled by the induction.

Every \(S\) in (10) preserves \(P_0\mathcal K\). Moreover, every vector of \(\mathcal K\) is obtained from that subspace by some operator on the left of (10). Explicitly, choose a unit gauge singlet \(\Omega\in\mathcal F\), and write an invariant vector as \(\eta=\sum_r\eta_r\otimes M_r\). The operator

\[
T_\eta=\sqrt n\sum_r|\eta_r\rangle\langle\Omega|\otimes M_r
\]

is invariant and satisfies \(T_\eta(\Omega\otimes I/\sqrt n)=\eta\). Hence

\[
\boxed{
\operatorname{span}\left\{
Q_{\alpha_1}\cdots Q_{\alpha_k}P_0\mathcal K:
k\ge0
\right\}=\mathcal K.
}
\tag{11}
\]

This is the required reachability statement. [Procesi, Theorem 5.14](https://arxiv.org/html/2605.22745v1#Thmtheorem5.14) states module spanning by open words of length \(<n^2\) in the mixed bosonic and fermionic algebra. The same filtration induction transfers this algebraic bound to (10)–(11): every correction has smaller total Clifford degree and can again use an open word of length \(<n^2\). This supplies no bound on the resulting coefficients or Gram operator. The linear word bound in [the same paper, Section 1.1](https://arxiv.org/html/2605.22745v1#S1.SS1) concerns one fermionic matrix and does not supply a subquadratic bound for the sixteen matrices here.

### Commutant

The same filtered contraction argument, now with no matrix output, shows that \(\operatorname{Cl}(W)^G\) is generated by the closed traces

\[
T_w=\operatorname{Tr}_V(Q_{\alpha_1}\cdots Q_{\alpha_k}).
\]

Their action on the singlet corner is accessible directly:

\[
P_0Q_{\alpha_1}\cdots Q_{\alpha_k}P_0
=\frac1n\,T_w\big|_{P_0\mathcal K}.
\tag{12}
\]

Since the gauge-invariant part of \(\operatorname{End}\mathcal F\) restricts to all of \(\operatorname{End}(A_0)\), equation (12) proves that the algebra generated by \(Q_\alpha,P_0\) has the full singlet corner.

An operator commuting with \(Q_\alpha,P_0\) is therefore scalar on \(P_0\mathcal K\). Equation (11) then makes it the same scalar on all of \(\mathcal K\). Thus

\[
\boxed{\{Q_1,\ldots,Q_{16},P_0\}'=\mathbb CI_{\mathcal K}.}
\tag{13}
\]

The restricted current algebra, rather than the unrestricted CAR alone, has supplied irreducibility.

## Exact detected return

Define

\[
\mathcal E(A)=P_{\rm ad}\Psi(A)P_{\rm ad},
\qquad
\mathcal R(A)=P_0\Psi(A)P_0.
\tag{14}
\]

Apply \(\Psi\) at each step and stop at the first \(P_0\) detection. The proof of [the return identity](majorana-singlet-return.md#exact-return-formula) applies with the confined channel. For clarity, \(\mathcal E(I)=P_{\rm ad}\), so \((I-\mathcal E)I=P_0\). A positive surviving fixed operator would also be fixed by \(\Psi\); its Hilbert–Schmidt Dirichlet form forces it to commute with every Hermitian Kraus operator. Equation (13), together with its support in \(P_{\rm ad}\), makes it zero. Therefore

\[
\boxed{
\sum_{k\ge0}\mathcal E^k(P_0)=I_{\mathcal K}.
}
\tag{15}
\]

At each fixed rank this also proves finite mean detection time for every input, by finite-dimensional convergence of powers of the positive surviving map. It supplies no uniform bound for an arbitrary input.

Condition the state \(P_0/m_0\) on exit into the adjoint summand. The resulting density is

\[
\boxed{
\rho_{\rm exit}
=\frac1{16m_0}\sum_\alpha S_\alpha S_\alpha^*,
\qquad
\mathcal E(P_0/m_0)=q\rho_{\rm exit}.
}
\tag{16}
\]

Equations (15)–(16) yield exact Green and mean-time formulas:

\[
\sum_{k\ge0}\mathcal E^k(\rho_{\rm exit})
=\frac{P_{\rm ad}}{qm_0},
\qquad
M(\rho_{\rm exit})
=\frac1q\frac{m_{\rm ad}}{m_0}.
\tag{17}
\]

The actual free Fock character is nonnegative, so \(m_{\rm ad}\le d\,m_0\). Substituting (9) gives the concrete positive bound

\[
\boxed{
M(\rho_{\rm exit})
\le\frac{\kappa}{8c_f}d
=d+\frac{n^2}{8}
=\frac98n^2-1.
}
\tag{18}
\]

The first return from \(P_0/m_0\), including its possible immediate self-return, has mean \(1+m_{\rm ad}/m_0\). The full output after an exit is exactly

\[
\sum_{k\ge0}\mathcal R\mathcal E^k(\rho_{\rm exit})
=P_0/m_0,
\tag{19}
\]

because \(\mathcal R(P_{\rm ad})=qP_0\).

The maximally mixed invariant density of the confined unital channel has singlet fraction

\[
\frac{m_0}{m_0+m_{\rm ad}}\ge\frac1{1+d}=\frac1{n^2}.
\tag{20}
\]

Equations (18) and (20) do not imply a polynomial upper bound on the worst initial hitting time or on the actual adjoint Gibbs hitting time.

## Full effective-energy identity

Let \(C\) act on \(\mathcal K\) through its fermion factor. It commutes with \(P_0,P_{\rm ad}\). The corrected channel has the exact drift

\[
\boxed{
\Psi(C)-C
=-\frac1{2\kappa}
\sum_{\alpha=1}^{16}[Q_\alpha,[Q_\alpha,C]].
}
\tag{21}
\]

The added \(P_0\) jump contributes no double commutator. There is no assertion that (21) is affine in \(C\): the external left-multiplication matrices remain inside the contractions.

Its singlet compression is already explicit. The normalized CAR comparison gives

\[
\frac1{16}\sum_\alpha S_\alpha^*C_{\rm ad}S_\alpha
=\left(1-\frac1{2d}\right)C_0+18n.
\]

Combining this with (7)–(8) proves

\[
\boxed{
P_0[\Psi(C)-C]P_0
=\frac1\kappa\left(144d\,I-\frac4nC_0\right).
}
\tag{22}
\]

The normalized exit density has

\[
\operatorname{Tr}(\rho_{\rm exit}C_{\rm ad})
=\frac{192}{5}nd-\frac65n,
\tag{23}
\]

the natural free adjoint mean. Its eventual output in (19) has the singlet mean \((192/5)nd\).

## Rank-linear full-energy drift

A spectral-band lemma avoids replacing the actual current by a scalar. Suppose a self-adjoint \(A\) and an operator \(T\) obey \(P_ETP_F=0\) whenever \(|E-F|>D\), where \(P_E\) are the spectral projectors of \(A\). Then

\[
\|[A,T]\|\le D\|T\|.
\tag{24}
\]

Here is an operator-norm proof. The scalar triangular-wave series is

\[
x=\frac{8D}{\pi^2}\sum_{k\ge0}
\frac{(-1)^k}{(2k+1)^2}
\sin\frac{(2k+1)\pi x}{2D},
\qquad |x|\le D.
\]

Apply it to \(\operatorname{ad}_A\) on the spectral support of \(T\). Each sine is a difference of two unitary conjugations divided by \(2i\), so its norm on \(T\) is at most \(\|T\|\). The sum of the absolute coefficients is \(D\), proving (24). The series converges in operator norm.

Fix a gamma direction \(I\), and split the real flavor space into its two eight-dimensional eigenspaces. Let \(C_+,C_-\) be their gauge Casimirs. The exact identity is

\[
C_I=2(C_++C_-)-F^2.
\tag{25}
\]

For a flavor vector \(v\), write \(Q_v=\sum_{\alpha,a}v_\alpha\psi_{\alpha a}L_a\). Its squared norm obeys

\[
\|Q_v\|^2\le2n\|v\|^2.
\tag{26}
\]

Indeed a normalized flavor combination is one real adjoint Majorana species. Its highest weights are bounded by \(\rho\); the fundamental coupling eigenvalues are \(\mu_i-i+1\ge-3(n-1)/2\). Equation (5) consequently gives \(\|Q_v\|^2\le[c_f/2+3(n-1)/2]\|v\|^2\le2n\|v\|^2\).

Write \(e_\alpha=v_++v_-\) for the orthogonal half-flavor decomposition, so \(Q_\alpha=Q_{v_+}+Q_{v_-}\). Each summand preserves \(\mathcal K\), commutes with the opposite half Casimir, and changes its own half representation only by adjoint fusion. Both endpoint highest weights are bounded by \(8\rho\), so their Casimir difference is at most \(18n\), as in [half-module fusion recovery](half-module-fusion-recovery.md). Also \(F^2|_{\mathcal K}\) has only the values \(0,2n\). Equations (24)–(26) imply

\[
\begin{aligned}
\|[C_I,Q_\alpha]\|
&\le38n\left(\|Q_{v_+}\|+\|Q_{v_-}\|\right)
\le76n^{3/2},\\
\|[C,Q_\alpha]\|&\le684n^{3/2}.
\end{aligned}
\tag{27}
\]

The second inequality in the first line uses \(\|v_+\|+\|v_-\|\le\sqrt2\).

Since \(\sum_\alpha Q_\alpha^2\le\kappa I\), rewrite (21) as \(\kappa^{-1}\sum_\alpha Q_\alpha[C,Q_\alpha]\) and use operator Cauchy–Schwarz. With \(\kappa\ge7n\),

\[
\boxed{
\|\Psi(C)-C\|
\le\frac1{\sqrt\kappa}
\left(\sum_\alpha\|[C,Q_\alpha]\|^2\right)^{1/2}
\le K_0 n,
\qquad K_0=\frac{2736}{\sqrt7}.
}
\tag{28}
\]

This retains every gamma direction and the complete finite fermion module.

For any input with finite mean detection time \(M\), the stopped energy and hitting-time entropy arguments therefore give

\[
\left|\operatorname{Tr}(\rho_{\rm out}C_0)
-\operatorname{Tr}(\rho C)\right|\le K_0nM,
\qquad
S(\rho_{\rm out})\ge S(\rho)-\log(eM).
\tag{29}
\]

For the actual adjoint multiplicity Gibbs input at source \(a=u/n\), this yields

\[
\boxed{
\log z_{\rm ad}(u/n)-\log z_0(u/n)
\le K_0u\,M+\log(eM).
}
\tag{30}
\]

There is no carrier entropy term in (30), because \(\mathcal K\) already contains multiplicity spaces. The bound (18) concerns \(\rho_{\rm exit}\), not that Gibbs input; even for the specified exit state its order \(n^2\) gives only a planar total allowance in (29). The remaining problem is a sufficiently small Gibbs-weighted mean or conditioning cost. Irreducibility and the polynomial stationary singlet fraction alone do not establish the same-source full-\(C\) trace comparison.
