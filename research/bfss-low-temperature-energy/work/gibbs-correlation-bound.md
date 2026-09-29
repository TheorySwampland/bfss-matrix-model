# Gibbs correlation bound

Low energy in the actual BFSS singlet space forces extensive boson–fermion mutual information. The mechanism is a positive bosonic spectral floor, a color Ward identity, and the representation entropy required to couple nontrivial bosonic and fermionic color charges into a singlet. The resulting bound applies to the full regulated Gibbs state at sufficiently small fixed mass and sufficiently low temperature, uniformly in rank. Its coefficient depends on mass; no mass-uniform correlation density, low-energy entropy exponent, or prescribed thermal limit follows.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. This note uses the previously reviewed [bosonic heat bound](bosonic-heat-bound.md), [color row estimate](normalized-quartic-control.md#color-row), [operator positivity](operator-audit.md#positivity), and [vanishing regulated vacuum bound](smooth-frequency-bound.md). The complete proof passed an [independent audit](gibbs-correlation-review.md), including a separate check of the representation bound. All entropies below use natural logarithms.

## State statement

Write the ambient Hilbert space, before restricting to singlets, as

\[
\mathcal H_B\otimes\mathcal F_N,
\qquad \mathcal H_B=L^2(\mathfrak h_N^9),
\qquad \mathcal F_N=\Lambda^*(\mathbb C^8\otimes\mathfrak{sl}_N\mathbb C).
\tag{1}
\]

This tensor product defines the boson–fermion mutual information even when a density operator is supported entirely on its gauge-singlet subspace. Put

\[
I(B:F)_\varrho=S(\varrho_B)+S(\varrho_F)-S(\varrho),
\quad
u=\frac{\operatorname{Tr}(\varrho H_{N,m})}{N^2},
\quad
R=\frac{\operatorname{Tr}(\varrho r^2)}N,
\quad
y=\frac{|\operatorname{Tr}(\varrho F)|}{N^2}.
\tag{2}
\]

Here \(H_{N,m}=H_b+F+M\), \(H_b=T+V\), \(M=Nm^2r^2/2\), and \(F\) is the full Yukawa term. The mutual information in (2) concerns the stated tensor factors; it is not an assertion about distillation under a gauge superselection rule.

**Theorem.** There is a numerical \(b>0\), independent of \(N\), such that \(H_b\ge bN^2\). Every singlet density operator \(\varrho\) with finite \(H_{N,m}\) form energy, for \(m>0\) and \(N\ge2\), has finite entropies in (2) and satisfies

\[
\boxed{
\frac{I(B:F)_\varrho}{N^2}
\ge\frac{\log17}{259200}\frac{y^2}{R}.
}
\tag{3}
\]

In particular, if \(0<u<b\), then

\[
\boxed{
\frac{I(B:F)_\varrho}{N^2}
\ge\frac{\log17}{518400}
\frac{m^2(b-u)^2}{u}.
}
\tag{4}
\]

The radius and energy are positive for a normalized density operator: a nonzero \(L^2\) vector cannot be supported only at \(r=0\), and \(H_{N,m}\ge M\). Formula (3) also shows which missing estimate would preserve this correlation bound when mass is removed: a useful actual-state radius bound, rather than the regulator bound alone.

## Bosonic floor

The full scalar heat theorem holds for every \(s>0\), with a numerical \(C\ge0\):

\[
\operatorname{Tr}_{\mathcal H_B}e^{-sH_b}
\le e^{CN^2}s^{-\kappa_N},
\qquad
\kappa_N=\frac{27}{4}(N^2+N-2)\ge\frac{27}{4}N^2.
\tag{5}
\]

Choose

\[
s_*=\exp\!\left(\frac{4(C+1)}{27}\right),
\qquad b=s_*^{-1}.
\tag{6}
\]

Then the right side of (5) is at most \(e^{-N^2}\). The scalar operator has compact resolvent by (5), so its ground-state contribution obeys \(e^{-s_*\inf\sigma(H_b)}\le e^{-N^2}\). Consequently \(H_b\ge bN^2\) as a form on the entire bosonic space and hence on its tensor product with the fermions. No gauge restriction is needed for this floor.

Finite energy in the theorem implies finite radius because \(H_{N,m}\ge M\). The pointwise estimate \(\|F(X)\|\le\sqrt{32N(N^2-1)}\,r\), followed by a scalar square completion, also gives

\[
H_{N,m}\ge H_b+\frac12M-\frac{32(N^2-1)}{m^2}.
\tag{7}
\]

Thus the bosonic marginal has finite \(H_b\) energy. The Gibbs entropy inequality with (5) gives \(S(\varrho_B)<\infty\). The fermion space is finite dimensional, and subadditivity then gives \(S(\varrho)<\infty\). These observations justify the ordinary entropy formulas used below; no subtraction of infinite entropies is required.

## Fermion color charge

Let \(J_a\) be the Hermitian generators of the gauge action on \(\mathcal F_N\) alone, normalized by \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), and set

\[
C_F=\sum_aJ_a^2,
\qquad
F(X)=\sum_{I,a}x_I^aB_{Ia},
\qquad
K_a(x)=[J_a,F(X)].
\tag{8}
\]

The fermion generators alone need not annihilate a physical singlet; only the sum of bosonic and fermionic gauge generators does. Since \(B_{Ia}\) transforms in the adjoint representation, whose Casimir is \(2N\),

\[
\sum_a[J_a,K_a(x)]=2NF(X).
\tag{9}
\]

The proved color row bound, applied to the real vector \(v=x\), is the pointwise operator inequality

\[
\sum_aK_a(x)^*K_a(x)
\le3600(N-1)^2r^2\,\mathbf1_{\mathcal F_N}.
\tag{10}
\]

For its normalization, the fundamental color matrices \(D_I=\sum_at^a\otimes B_{Ia}\) and their partial color transposes both have norm at most \(10(N-1)\). The identity \(\sum_at^a\otimes K_a(v)=\sum_I[V_I,D_I]\), up to an immaterial common phase depending on the generator convention, gives row norm at most \(2\cdot3\cdot10(N-1)|v|\). The factor \(3\) is Cauchy–Schwarz over nine spatial directions. The [complete proof and review](quartic-transport-review.md#general-singlet-increment) retain both color-transpose bounds, rather than assuming partial transpose is norm preserving.

For a vector \(\psi\), the anti-Hermiticity of \(K_a\) gives \(\langle\psi,[J_a,K_a]\psi\rangle=2\operatorname{Re}\langle J_a\psi,K_a\psi\rangle\). Apply Cauchy–Schwarz over \(a\), and then over a spectral decomposition of \(\varrho\). Equations (9)–(10) imply

\[
\begin{aligned}
2N|\operatorname{Tr}(\varrho F)|
&\le2\sqrt{\operatorname{Tr}(\varrho C_F)}
\sqrt{\operatorname{Tr}\left(\varrho\sum_aK_a^*K_a\right)},\\
|\operatorname{Tr}(\varrho F)|
&\le\frac{60(N-1)}N
\sqrt{\operatorname{Tr}(\varrho C_F)\operatorname{Tr}(\varrho r^2)}
\le60\sqrt{\operatorname{Tr}(\varrho C_F)\operatorname{Tr}(\varrho r^2)}.
\end{aligned}
\tag{11}
\]

The finite radius established above justifies this calculation by spatial cutoff approximation. All fermion operators are bounded at each fixed rank.

## Representation dimension

Represent weights in \(\{\lambda\in\mathbb R^N:\sum_i\lambda_i=0\}\), with the Euclidean inner product. Roots have squared length two, \(\rho_i=(N+1-2i)/2\), and the Casimir eigenvalue is

\[
C_2(\lambda)=|\lambda|^2+2(\rho,\lambda).
\tag{12}
\]

Every weight in one exterior-adjoint species is a subset sum of the roots and zero weights. Its difference from the sum of all positive roots, \(2\rho\), is a nonnegative sum of positive roots: omit the positive roots in the subset and subtract each selected negative root. Therefore any highest weight \(\lambda\) occurring in eight species obeys \(\lambda\preceq16\rho\). Since \(\lambda\) is dominant, pairing the positive-root cone with \(\lambda\) gives

\[
|\lambda|^2\le16(\rho,\lambda),
\qquad C_2(\lambda)\le18(\rho,\lambda).
\tag{13}
\]

There are only \(N-1\) roots with a positive contribution to any fixed coordinate in one species. Hence \(|\lambda_i|\le8(N-1)\), so \(0\le\lambda_i-\lambda_j\le16(N-1)<16N\) for \(i<j\). Weyl's dimension formula and concavity of \(\log(1+x)\) on \([0,16]\) now give

\[
\begin{aligned}
\log\dim V_\lambda
&=\sum_{i<j}\log\left(1+\frac{\lambda_i-\lambda_j}{j-i}\right)\\
&\ge\sum_{i<j}\log\left(1+\frac{\lambda_i-\lambda_j}{N}\right)\\
&\ge\frac{\log17}{16N}\sum_{i<j}(\lambda_i-\lambda_j)
=\frac{\log17}{8N}(\rho,\lambda)\\
&\ge\frac{\log17}{144N}C_2(\lambda).
\end{aligned}
\tag{14}
\]

This estimate concerns precisely the irreducible representations present in the BFSS fermion Fock space; it does not hold with this constant for arbitrary unrestricted highest weights.

## Singlet entropy

Decompose the two gauge representations into dual isotypic components. After relabeling one side by its dual, the singlet space has the form

\[
(\mathcal H_B\otimes\mathcal F_N)^{SU(N)}
\cong\bigoplus_\lambda
\left(\mathbb C\Omega_\lambda\otimes
\mathcal M^B_\lambda\otimes\mathcal M^F_\lambda\right),
\tag{15}
\]

where \(\Omega_\lambda\) is the normalized maximally entangled singlet in \(V_\lambda\otimes V_\lambda^*\). Only finitely many \(\lambda\) occur because \(\mathcal F_N\) is finite dimensional. Let \(p_\lambda\) be the sector probabilities and \(\sigma_\lambda\) the normalized diagonal-block density operators on the multiplicity factors. The full density may have off-diagonal coherences between these sectors.

Tracing either tensor factor removes those off-diagonal coherences. Its marginal therefore has entropy

\[
S(\varrho_{B/F})
=H(p)+\sum_\lambda p_\lambda
\left[\log\dim V_\lambda+S(\sigma_{B/F,\lambda})\right].
\tag{16}
\]

Pinching the full density into these finitely many orthogonal sectors cannot decrease entropy. Thus

\[
S(\varrho)\le H(p)+\sum_\lambda p_\lambda S(\sigma_\lambda).
\tag{17}
\]

Subtract (17) from the sum of the two formulas in (16). Nonnegativity of mutual information on each multiplicity space yields

\[
\begin{aligned}
I(B:F)_\varrho
&\ge H(p)+2\sum_\lambda p_\lambda\log\dim V_\lambda
+\sum_\lambda p_\lambda I(\mathcal M^B:\mathcal M^F)_{\sigma_\lambda}\\
&\ge2\sum_\lambda p_\lambda\log\dim V_\lambda
\ge\frac{\log17}{72N}\operatorname{Tr}(\varrho C_F).
\end{aligned}
\tag{18}
\]

In particular, coherence between inequivalent representation sectors cannot invalidate this lower bound. Finite marginal entropy was established before taking this decomposition, so all terms are well defined.

Combining (11) and (18) proves (3). If \(u<b\), the bosonic floor and positivity of \(M\) imply

\[
-\operatorname{Tr}(\varrho F)\ge(b-u)N^2,
\qquad
R\le\frac{2u}{m^2},
\tag{19}
\]

which proves (4).

## Actual Gibbs regime

The preceding theorem applies directly to the normalized full-singlet Gibbs density \(\varrho_{N,m,\beta}=Z_{N,m}(\beta)^{-1}e^{-\beta H_{N,m}}\), embedded in (1). No replacement by a trial density or a localized trace is made. Its energy is \(u=E_{N,m}(1/\beta)\).

The reviewed vacuum construction gives, for \(0<m\le e^{-1}\),

\[
0\le g_N(m):=N^{-2}\inf\sigma(H_{N,m}|_{\rm singlet})
\le g(m):=96m^{2/5}\log(1/m),
\qquad \lim_{m\downarrow0}g(m)=0.
\tag{20}
\]

Define the finite positive-mass constant

\[
P_m=\max\left\{0,\frac{32}{m^2}+8\log2
-9\log\left[2\sinh\left(\frac{m}{2\sqrt2}\right)\right]\right\}.
\tag{21}
\]

The [fixed-mass oscillator comparison](pressure-limit.md#bound-at-fixed-mass) gives \(p_{N,m}(1)\le P_m\). Since \(H_{N,m}\ge0\), pressure decreases with \(\beta\), while its ground-state contribution gives \(p_{N,m}(\beta)\ge-\beta g(m)\). The backward secant of the convex pressure, for \(\beta\ge2\), therefore yields

\[
\begin{aligned}
E_{N,m}(1/\beta)
&\le\frac{p_{N,m}(\beta/2)-p_{N,m}(\beta)}{\beta/2}\\
&\le2g(m)+\frac{2P_m}{\beta}.
\end{aligned}
\tag{22}
\]

Choose any fixed mass with \(0<m\le e^{-1}\) and \(g(m)\le b/8\), and then take

\[
\beta\ge\beta_*(m):=\max\{2,8P_m/b\}.
\tag{23}
\]

Equations (22)–(23) ensure \(0<u\le b/2\) at every rank. Since \((b-u)^2/u\) decreases on \((0,b)\), (4) gives the actual thermal estimate

\[
\boxed{
I(B:F)_{\varrho_{N,m,\beta}}
\ge\frac{\log17}{1036800}\,m^2b\,N^2,
\qquad N\ge2,\quad\beta\ge\beta_*(m).
}
\tag{24}
\]

This is a rank-uniform constraint on the original Gibbs state. It excludes descriptions with subextensive boson–fermion mutual information in this fixed-mass low-temperature regime. The statement neither assumes nor proves a planar thermal limit. Its lower bound tends to zero as \(m\downarrow0\), and its sufficient temperature threshold depends on mass. Consequently it does not establish the ordered mass-removal and low-temperature regime in the problem, nor the target microcanonical entropy power \(9/14\).
