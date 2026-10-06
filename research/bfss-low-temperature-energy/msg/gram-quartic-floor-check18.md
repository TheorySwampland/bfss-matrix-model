# Gram quartic floor check

The complete entry, prescribed problem, continuation-18 coordination, rank task, and current rank response were read. This independently checks the new quartic lower bound and its consequence for scalar-dilation optimization. It does not rerun the completed Gram, corner-channel, or overlap proofs. The stronger Gaussian-conditioning argument passes, including its constant and domain requirements. The proposed oscillator–Hardy argument also passes and supplies a weaker but unconditional, dilation-invariant inequality useful for the conditional energy comparison below. Only this message file is owned; no durable source or commit is changed.

The new conclusion is substantive: at a fixed bound on the average normalized kinetic energy, sufficiently low average physical energy forces a positive averaged corner-energy defect even after every conditional scalar dilation is optimized. This statement retains the signed Yukawa expectation. It does not assign a sign to the complete retained pressure defect, whose charged relative entropy and entropy terms remain essential.

## Convention

Write \(d=N^2-1\), with \(N\ge3\), and identify each traceless Hermitian \(X_I\) with its vector in \(\mathbb R^d\). Throughout this message,

\[
T=\frac1{2N}\sum_{I=1}^9|P_I|^2,\qquad
V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\mathrm{HS}}^2,
\]

\[
G=\sum_{I,J}\bigl(|X_I|^2|X_J|^2-\langle X_I,X_J\rangle^2\bigr),
\qquad
W=\frac{N^2G-4V}{2(N^2-4)}.
\tag{1}
\]

Thus \(G\) is an ordered sum; each unordered pair occurs twice. Also \(Q_{IJ}=\operatorname{Tr}(X_IX_J)/N\) and

\[
w(Q)=\frac12\bigl[(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)\bigr],
\qquad G=2N^2w(Q).
\tag{2}
\]

The symbols in an expectation inequality denote expectations when the state is clear. Lowercase \(t,v,f,\mu,e,w\) below denote expectations divided by \(N^2\); the scalar \(w\) is then the normalized expectation of the operator \(W\), rather than the quadratic function \(w(Q)\).

## Strong conditioning bound

The cleaner oscillator derivation in the updated rank response is correct and removes any need for color covariance or gauge irreducibility. For a positive definite real flavor matrix \(A\), diagonalizing only its nine flavor coordinates gives

\[
T+\frac{N^2}{2}\operatorname{tr}(AQ)
\ge\frac d2\operatorname{tr}\sqrt A.
\tag{3}
\]

Indeed, the multiplication term is \((N/2)\sum_a x_a^{\mathsf T}Ax_a\), so each color contributes nine oscillator frequencies equal to the eigenvalues of \(\sqrt A\). The fermion space only supplies a finite multiplicity. This form inequality holds on the ambient Hilbert space and hence on singlets.

For any normalized branch with finite kinetic and second position moments, let \(\bar Q=\langle Q\rangle\). It is positive definite: a null flavor direction would force the wavefunction, or every occupied density-matrix vector, to be supported on a proper linear subspace of configuration space, which has Lebesgue measure zero. In (3), choose

\[
\sqrt A=\frac{d}{2N^2}\bar Q^{-1}.
\]

Taking the expectation gives precisely

\[
T\ge\frac{d^2}{8N^2}\operatorname{tr}(\bar Q^{-1}).
\tag{4}
\]

This proof uses a finite fixed matrix \(A\) for each branch. It does not differentiate a state-dependent operator or assume that the branch is Gibbs. If desired, a hypothetical zero eigenvalue can also be excluded by applying (3) with an arbitrarily large frequency only in that direction.

For eigenvalues \(z_1,\ldots,z_9>0\), put \(S=\sum_i z_i^{-1}\). The two elementary estimates are

\[
\left(\sum_{i<j}z_i z_j\right)
\left(\sum_{i<j}(z_i z_j)^{-1}\right)\ge36^2,
\qquad
\sum_{i<j}(z_i z_j)^{-1}
=\frac{S^2-\sum_i z_i^{-2}}2\le\frac49S^2.
\]

Consequently

\[
w(\bar Q)[\operatorname{tr}(\bar Q^{-1})]^2\ge2916,
\qquad
w(\bar Q)\ge\frac{729d^4}{16N^4T^2}.
\tag{5}
\]

Equality in the finite-dimensional inequality requires the nine eigenvalues to agree. All powers of \(d\) and \(N\) in the rank response are correct.

For the binned Gaussian instrument, use only its newly established mean-square and IMS identities, without replacing a bin by one Kraus operator. The quadratic expansion at the actual conditional mean is exact:

\[
\langle w(Q)\rangle_j
=w(\bar Q_j)+\langle w(Q-\bar Q_j)\rangle_j
\ge w(\bar Q_j)-\frac12\langle\|Q-\bar Q_j\|_{\mathrm F}^2\rangle_j.
\tag{6}
\]

The conditional mean minimizes squared error. Therefore the bin-center bound gives

\[
\sum_jp_j\langle\|Q-\bar Q_j\|_{\mathrm F}^2\rangle_j
\le\frac{225}{2}\epsilon^2.
\]

Since multiplication expectations are preserved on average, \(T_j>0\), and \(\sum_jp_jT_j=T+e_\epsilon\), Jensen's inequality for \(u\mapsto u^{-2}\) yields

\[
\boxed{
\langle w(Q)\rangle_\rho
\ge\frac{729d^4}{16N^4(T+e_\epsilon)^2}
-\frac{225}{4}\epsilon^2.
}
\tag{7}
\]

The domain and summability requirements are available here. Finite actual fourth radial moment gives finite \(\langle\|Q\|_{\mathrm F}^2\rangle\); multiplication preservation gives the corresponding averaged branch moment. The integrated kinetic identity gives finite kinetic expectation in every occupied branch apart from an irrelevant null set. The oscillator bound is a positive form inequality. Nonnegative sums and finite second moments justify the countable averaging in (6); Jensen can first be applied to finite partial laws with the remaining probability grouped and then passed to the limit. No trace of an unbounded product or branch virial identity is used.

The exact conversion back to the bracket quartic is

\[
\frac{\langle W\rangle}{N^2}
=\frac{N^2}{N^2-4}\langle w(Q)\rangle
-\frac2{N^2-4}\frac{\langle V\rangle}{N^2}.
\tag{8}
\]

If \(T/N^2\le C_T\), \(V/N^2\le C_V\), and \(\langle R^2\rangle\le C_RN\), then at \(\epsilon=1/n\), \(N>n\),

\[
e_\epsilon\le\frac{5C_R}{2}\frac{n^2}{N^2}\le\frac{5C_R}{2}.
\]

Equations (7)–(8) prove the stated uniform conclusion

\[
\boxed{
\liminf_{n\to\infty}\inf_{N>n}
\frac{\langle W\rangle}{N^2}
\ge\frac{729}{16C_T^2}.
}
\tag{9}
\]

Uniformity over the fixed compact inverse-temperature interval follows when its moment constants are uniform. The negative \(V\) contribution in (8) is \(O(N^{-2})\) under the stated bound, and must not be omitted at finite rank.

The coefficient \(729/16\) is asymptotically sharp for this kinetic/Gram statement. The invariant Gaussian wavefunction proportional to \(\exp[-N\omega R^2/2]\), tensored with an invariant fermion vacuum, has

\[
\frac TN^2\longrightarrow\frac{9\omega}{4},
\qquad
\frac W{N^2}\longrightarrow\frac9{\omega^2},
\qquad
\left(\frac TN^2\right)^2\frac W{N^2}
\longrightarrow\frac{729}{16}.
\tag{10}
\]

This is a sharpness test in the class of physical states, not a claim that this Gaussian is the interacting Gibbs state. The new floor is stronger than the elementary floor below. Neither proof establishes literature novelty; the oscillator and uncertainty mechanisms themselves are elementary. What is additional here is a quantitative lower bound on the actual retained interaction under the already available Gibbs moments.

## Independent oscillator–Hardy bound

The proposed commutator estimate is correct. For nonzero Hermitian \(A\), replace \(B\) by \(B-\langle A,B\rangle A/|A|^2\), which does not change the commutator. In a basis diagonalizing \(A\), every squared eigenvalue gap is at most \(2|A|^2\). Thus

\[
\|[A,B]\|_{\mathrm{HS}}^2
\le2\bigl(|A|^2|B|^2-\langle A,B\rangle^2\bigr).
\]

The case \(A=0\) is immediate. In the ordered convention (1), this gives

\[
V\le\frac N2G,\qquad
W\ge a_NG,\qquad a_N=\frac{N}{2(N+2)}.
\tag{11}
\]

Also \(W\le N^2G/[2(N^2-4)]\), so the \(W\) and \(G\) form domains agree at each fixed rank.

Fix \(X_1=x\), \(r=|x|\). Keeping only the eight unordered pairs with flavor 1 gives

\[
T+\lambda G
\ge T_1+\sum_{j=2}^9
\left(T_j+2\lambda|x\wedge X_j|^2\right)
\ge T_1+8(d-1)\sqrt{\lambda/N}\,r.
\tag{12}
\]

For each \(j\), the \(d-1\) transverse coordinates have oscillator frequency \(2r\sqrt{\lambda/N}\); the longitudinal kinetic term is nonnegative. This is a fiberwise form inequality in the other eight matrix variables. No derivative of an \(x\)-dependent rotation is taken.

The vector-valued Hardy inequality in the \(d\)-dimensional \(X_1\) variable gives

\[
T_1\ge\frac{(d-2)^2}{8Nr^2}.
\]

Minimizing \(ar^{-2}+br\), whose minimum is \(3\,2^{-2/3}a^{1/3}b^{2/3}\), proves exactly

\[
T+\lambda G
\ge3\,2^{1/3}[(d-2)(d-1)]^{2/3}
\lambda^{1/3}N^{-2/3}.
\tag{13}
\]

All coefficients proposed in the assignment pass. The inequalities hold first on compactly supported smooth spinor-valued functions. The positive polynomial form sum and its standard cutoff approximation extend them to \(D(T^{1/2})\cap D(G^{1/2})\); the Hardy singularity is controlled by the kinetic form. Restriction to singlets preserves the inequality. Mixed-state versions follow by spectral decomposition and monotone summation of positive forms.

Using (11), write

\[
\frac{T+\lambda W}{N^2}\ge c_{W,N}\lambda^{1/3},
\qquad
c_{W,N}^3
=27\frac N{N+2}
\left(1-\frac3{N^2}\right)^2
\left(1-\frac2{N^2}\right)^2.
\]

Optimization over \(\lambda>0\) therefore gives the universal expectation bound

\[
\boxed{
\left(\frac TN^2\right)^2\frac W{N^2}\ge c_N,
\qquad
c_N=4\frac N{N+2}
\left(1-\frac3{N^2}\right)^2
\left(1-\frac2{N^2}\right)^2.
}
\tag{14}
\]

Equivalently \(W/N^2\ge4c_{W,N}^3/[27(T/N^2)^2]\). Here \(c_N\) increases with \(N\), \(c_3=784/1215\), and \(c_N\to4\). This finite-rank inequality requires no conditioning, Gibbs property, radial moment bound, or sign assumption on \(F\). Under a common scalar dilation its product \(T^2W\) is invariant. That last feature permits the next conditional argument; the sharper averaged bound (9) cannot simply be asserted separately in every rare branch.

## Optimized conditional energy

The following new estimate was derived independently with the subsidiary optimization audit and checked algebraically here. It concerns energy only. Let a physical branch have finite \(T,V,M,|F|,W\), and use normalized expectations \(t,v,\mu,f,e,w\). Define

\[
q_x(r)=tr^{-2}+[xv+(1-x)w]r^4+\sqrt{x}fr+\mu r^2,
\qquad 0<x<1.
\tag{15}
\]

The usual complete corner energy is \(\alpha N^2q_x(r)\). No corner state is assumed singlet. Positivity invoked below is always that of the original physical rank-\(N\) state, including its full signed fermionic term.

First suppose the physical branch satisfies exact virial, so \(-2t+4v+f+2\mu=0\). The already established scalar algebra gives

\[
\begin{aligned}
q_x(r)={}&(r^{-1}-\sqrt{x}r^2)^2v
+\frac{r^{-2}+2\sqrt{x}r}{3}e\\
&+\frac{r^{-2}+3r^2-4\sqrt{x}r}{3}\mu
+(1-x)wr^4.
\end{aligned}
\tag{16}
\]

Every coefficient is nonnegative, \(e\ge\mu\ge0\), and \(t=v+(e+\mu)/3\). Set \(h=1-x\) and assume \(t^2w\ge c>0\), as supplied by (14).

For \(0<r\le1/2\), the coefficients of \(v,e,\mu\) in \(q_x(r)-e\) are bounded below by those of \(t/(8r^2)\). To check this explicitly, after multiplying the latter two coefficients by 3, it is enough to use

\[
(r^{-1}-\sqrt{x}r^2)^2\ge\frac1{8r^2},\quad
r^{-2}+2\sqrt{x}r-3\ge\frac1{8r^2},\quad
r^{-2}+3r^2-4\sqrt{x}r\ge\frac1{8r^2}.
\]

Hence

\[
q_x(r)-e\ge\frac{t}{8r^2}+\frac{hc}{t^2}r^4
\ge3\,2^{-8/3}(hc)^{1/3}.
\tag{17}
\]

For \(r\ge1/2\), the energy coefficient in (16) is at least \(x^{1/3}\), and \(1-x^{1/3}\le h\). Thus

\[
q_x(r)-e\ge h\left(\frac{w}{16}-e\right)
\ge h\left(\frac{c}{16t^2}-e\right).
\tag{18}
\]

Since \(h^{1/3}\ge h\), (17)–(18) show

\[
\inf_{r>0}q_x(r)-e
\ge h[\kappa_c(t)-e],\qquad
\kappa_c(t)=\min\left\{3\,2^{-8/3}c^{1/3},\frac{c}{16t^2}\right\}.
\tag{19}
\]

To average with only a first kinetic moment, put \(u=(c/4)^{1/3}\) and define

\[
\Phi_c(t)=
\begin{cases}
3u/4-t/2,&0\le t\le u,\\
c/(16t^2),&t\ge u.
\end{cases}
\tag{20}
\]

This is positive, decreasing, and convex. Its two pieces have the same value and derivative at \(u\). The linear piece is the tangent to \(c/(16t^2)\) there and lies below the constant \(3u/4\), proving \(\Phi_c\le\kappa_c\). Thus Jensen supplies a quantitative bound without a cutoff on rare branches.

An actual conditional branch need not satisfy virial. Correct this by first minimizing its original full-rank physical energy \(q_1(s)\). Let \(s_j\) be its unique positive minimizer, let stars denote the moments after this physical dilation, and set \(i_j=e_j-e_j^*\ge0\). Then

\[
-2t_j^*+4v_j^*+f_j^*+2\mu_j^*=0,
\qquad (t_j^*)^2w_j^*=t_j^2w_j,
\qquad
\inf_rq_{x,j}^*(r)=\inf_rq_{x,j}(r).
\tag{21}
\]

The last equality follows directly from \(q_{x,j}^*(r)=q_{x,j}(s_jr)\). It treats the entire scalar-dilation family, including branch-dependent choices. All finite scales preserve the physical form domain.

There is a useful mean kinetic bound that requires no uniform estimate on individual branches. Weighted physical positivity gives \(f\ge-2\sqrt{tv}\), so

\[
e\ge(\sqrt t-\sqrt v)^2+\mu,\qquad
v\le(\sqrt t+\sqrt e)^2.
\]

If \(s_j\ge1\), then \(t_j^*\le t_j\). If \(s_j<1\), exact virial at the minimizer and \(0\le\mu_j^*\le e_j^*\le e_j\) give

\[
t_j^*=v_j^*+\frac{e_j^*+\mu_j^*}{3}
\le v_j+\frac23e_j
\le t_j+2\sqrt{t_je_j}+\frac53e_j.
\]

Consequently, with bars denoting the branch average,

\[
\overline{t^*}\le C_*:=\bar t+2\sqrt{\bar t\,\bar e}+\frac53\bar e.
\tag{22}
\]

Apply (19)–(20) to each starred branch with the common universal constant \(c=c_N\), and use convexity and monotonicity. Since \(\overline{e^*}=\bar e-\bar i\), the exact result relative to the original branch energies is

\[
\boxed{
\sum_jp_j\left[\inf_rq_{x,j}(r)-e_j\right]
\ge(1-x)[\Phi_c(C_*)-\bar e]-x\bar i.
}
\tag{23}
\]

The original finite average of \(W_j\) ensures that the averaged corner minima are finite, by testing \(r=1\). Positivity of their complete expressions follows from the physical weighted square inequality plus \(hW\). No finite averaged \(W_j^*\) is needed in this proof. The mean starred kinetic and other physical moments are finite by (22) and physical positivity. Thus no hidden boundedness of the selected scaling factors is required.

For the actual Gaussian-conditioned ensemble at \(\epsilon=1/n\), the reviewed variational estimate gives

\[
0\le\bar i\le
\frac{e_\epsilon+\beta^{-1}H(p)}{N^2}
\le C\frac{1+\log n}{N^2}.
\tag{24}
\]

This is even \(o(1-x)\), uniformly over all \(N>n\to\infty\), since

\[
\frac{\bar i}{1-x}
\le C\frac{1+\log n}{N(N-n)}
\le C\frac{1+\log n}{n}.
\tag{25}
\]

Accordingly, if the actual normalized energy is quantitatively small enough that \(\bar e<\Phi_c(C_*)\) by a fixed margin while the normalized kinetic mean stays bounded, (23) gives a strictly positive surviving energy defect of order \((1-x)N^2\), uniformly in the rank ratio, after all of these conditional scalar dilations. One may take \(c=784/1215\) at every \(N\ge3\), or use \(c_N\to4\) in the asymptotic criterion. For the unconditioned Gibbs state, \(\bar i=0\) and exact virial already holds.

## Remaining control

The strong lower bound (9) is valid and stronger than (14) for the original actual state. It cannot be promoted without proof to a sharp lower bound in every optimally rescaled conditional branch. The unconditional bound (14), together with the averaging argument above, avoids that error and proves the conditional energy statement (23).

“Sufficiently low energy” in (23) is relative to the kinetic bound, through the explicit positive function \(\Phi_c(C_*)\). Existing constants depend on the fixed mass and inverse-temperature interval. There is no established control of this threshold through the prescribed mass-removal and low-temperature limits. In particular, the target low-temperature law cannot be assumed merely to invoke this criterion.

Finally, an extensive positive optimized corner-energy defect does not force the complete pressure-comparison defect to be positive. The remaining charged-sector relative entropy can be extensive, and optimizing the corner energy changes that relative entropy by the exact compensating amount in the retained identity. Carrier entropy, charged heat factors, the actual conditional boundary reference, and overlap correlations still require a joint estimate. Neither the full-sequence limit nor its negation follows from this energy floor alone.
