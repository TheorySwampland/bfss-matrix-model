# SU(3) half-integral fixed tail

Date: 2026-10-12. Status: new extension of the actual signed ordinary threshold and global exclusion theorem to half-integral fixed tails, pending independent review. The unit [ENTRY.md](../ENTRY.md), current [status](../STATUS.md), and [batch 018](../output/batch-018.md) were read. This note adds the missing physical channel construction; it does not repeat the completed geometric or Schur arguments.

## Result

Fix half-integers

$$
m>4,\qquad \tfrac12\le r\le m,
$$

and consider dominant ordinary Spin(9) labels

$$
\lambda=(n,b,m,r),\qquad
n,b\in\tfrac12+\mathbb Z,\qquad n\ge b\longrightarrow\infty.
$$

Put

$$
p=\left\lceil\frac{m+r-4}{2}\right\rceil\ge1.
\tag{1}
$$

For either canonical conjugation sign $\chi=\pm1$, the actual essential threshold satisfies

$$
\boxed{
\tau_{\lambda,\chi}
=3p^{2/3}b^{2/3}+o(b^{2/3}),
\qquad
\tau_{\lambda,\chi}
\le3p^{2/3}b^{2/3}+O(b^{-1/3}).
}
\tag{2}
$$

Both estimates are uniform in every $n\ge b$. There is no exceptional sign on this lattice. Equation (2) is equality of the two leading coefficients, not a claim that the two actual thresholds are exactly equal at finite $b$.

There are also $b_0,c>0$, depending on the fixed tail, such that for $b\ge b_0$, every $n\ge b$, and either sign, the actual physical form obeys

$$
\boxed{
q_3[\psi]-\tau_{\lambda,\chi}\|\psi\|^2
\ge c\int
\min\left\{b^{2/3},\frac{b^2}{\rho^2}\right\}
|\psi(X)|^2\,dX,
\qquad \rho=|X|.
}
\tag{3}
$$

At $\rho=0$ use the first entry of the minimum. Consequently

$$
\inf\sigma(H_{3,\lambda,\chi})=\tau_{\lambda,\chi},
\qquad
\sigma_{\mathrm p}(H_{3,\lambda,\chi})
\cap(-\infty,\tau_{\lambda,\chi}]=\varnothing.
\tag{4}
$$

These are ordinary-sector statements at each restriction's own threshold. Exact superspin thresholds and energies strictly above the ordinary threshold are outside the conclusion.

## Minimal pair with an odd internal factor

The neutral SU(2) oscillator and its frequency are fixed in [the channel branch calculation](su2-fixed-tail-channel-branch.md): occupation $N=2p$ costs $2\sqrt2p|y|$, and its purely bosonic Spin(8) fiber is

$$
K_p^{\mathrm b}=
\operatorname{Sym}^p(8_v)\otimes\operatorname{Sym}^p(8_v).
\tag{5}
$$

The common stabilizer of independent internal and outer vectors is $K=\operatorname{Spin}(7)$. Write $H_a=(a,0,0)$ and $S=(\tfrac12,\tfrac12,\tfrac12)$. Since $8_v\downarrow_K=1\oplus7$, each factor of (5) contains $H_j$ for $0\le j\le p$.

Use specifically the even outer Cartan fermion summand $44$ and the odd internal Cartan summand $128$. Their restrictions give

$$
44\downarrow_K=H_2\oplus2H_1\oplus3H_0,
\qquad
128\downarrow_K=2\cdot48\oplus4S
\supset H_1\otimes S.
\tag{6}
$$

Thus an outer $44$ tensored with one bosonic orientation factor contains every $H_a$, $0\le a\le p+2$, while the inner $128$ tensored with the other factor contains $H_l\otimes S$ for $0\le l\le p+1$.

Put $M=m-\tfrac12$ and $R_0=r-\tfrac12$. These are integers. Choose

$$
a+l=M+R_0,
\qquad R_0\le a\le p+2,
\qquad R_0\le l\le p+1.
\tag{7}
$$

Such integers exist because $M\ge R_0$ and $M+R_0=m+r-1\le2p+3$; dominance also gives $R_0\le p+1$. The product $H_a\otimes H_l$ contains the two-row type $(M,R_0,0)$. Its Cartan product with $S$ is

$$
\sigma=(m,r,\tfrac12).
\tag{8}
$$

This type is admitted by $\lambda\downarrow_K$: the intermediate Spin(8) weight $(b,m,r,\tfrac12)$ satisfies both interlacings. Consequently the required finite occurrence is already present in

$$
44_{\mathrm{out}}\otimes128_{\mathrm{in}}\otimes K_p^{\mathrm b}.
\tag{9}
$$

All fast creators in this witness are bosonic. Its half-integral character comes from the internal Cartan fermion factor. This allocation is the useful extra information beyond an unsigned Spin(7) character occurrence.

The existing first-two-coordinate weight bound says that every full level $N$ capable of carrying $\lambda$ obeys $m+r\le N+4$. Internal residual color neutrality makes $N$ even. Hence (1) is the exact minimum possible neutral pair number. This necessity includes all fast fermions and every outer Clifford summand.

## Stable physical lift and both signs

The details are recorded in [half-integral channel branch](su3-half-integral-channel-branch.md). Here the construction is made explicit because the physical normalizer and the two conjugation signs are essential.

Tensor reciprocity applied to (9) supplies an intermediate Spin(9) constituent $\eta\subset\lambda\otimes44$ and a Spin(8) constituent

$$
\beta\subset128\downarrow_{\operatorname{Spin}(8)}\otimes K_p^{\mathrm b}
$$

whose restrictions to $K$ share a type. Both $\eta$ and $\beta$ are half-integral, and $|\eta_i-\lambda_i|\le2$. The common stabilizer type gives

$$
\eta_3\le\beta_1,\qquad
\eta_4\le\beta_2,\qquad
|\beta_4|\le\eta_3.
$$

For sufficiently large $b$, define

$$
\mu=
\left(\eta_2,
\max\{\eta_3,\beta_2\},
\max\{\eta_4,\beta_3\},
|\beta_4|\right).
\tag{10}
$$

This is a dominant half-integral Spin(9) weight, it interlaces $\beta$, and

$$
b-2\le\mu_1\le b+2,
\qquad \mu_2,\mu_3,\mu_4=O_{m,r}(1).
\tag{11}
$$

The physical inner reflection exchanges the Spin(8) constituents with last coordinate $\beta_4$ and $-\beta_4$. Here $|\beta_4|\ge\tfrac12$, so they are inequivalent and form an exchanged pair. Their extension to the disconnected stabilizer is unique up to equivalence, with the prescribed central character. The same pair occurs in $\mu\downarrow_{\operatorname{Spin}(8)}$. It therefore admits the physical normalizer intertwiner without changing $\mu_1$. This avoids the integral self-associated case $\beta_4=0$, where an extra first-row parity choice can be necessary.

The weights $\eta,\mu$ satisfy the exact scalar-harmonic feasibility inequalities

$$
\min(\eta_i,\mu_i)\ge\max(\eta_{i+1},\mu_{i+1}),
\qquad i=1,2,3.
\tag{12}
$$

Let $D=\sum_i|\eta_i-\mu_i|$ and $d_i=\min(\eta_i,\mu_i)-\max(\eta_{i+1},\mu_{i+1})$. The [exact harmonic multiplicity](minimal-channel-orbit.md) is

$$
\sum_{\ell\ge0}
\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\eta,V_\mu\otimes\mathcal H_\ell)t^\ell
=t^D\prod_{i=1}^3\left(\sum_{j=0}^{d_i}t^{2j}\right)
\left(\sum_{j=0}^{2\min(\eta_4,\mu_4)}t^j\right).
\tag{13}
$$

Since both fourth coordinates are at least $\tfrac12$, the last factor contains $1+t$. The same physical internal type $\mu$ therefore couples to $\eta$ through consecutive outer harmonic degrees $D,D+1$. Coupling back to the even outer $44$ gives the original $\lambda$ for both degrees. Physical internal SU(2) conjugation is trivial, and the even outer factor contributes no Clifford-parity sign, so the two outer antipodal parities are precisely $\chi=+1$ and $\chi=-1$ under the canonical convention. Both signs use the same level $2p$ and the same internal $\mu$ in (11).

## Actual threshold

Every internal label admitted in the ordinary outer channel has first row at least $b-2$. If such a physical label admitted a neutral principal level below $2p$, coupling it to its admitted outer factor would contradict $m+r\le N+4$. The uniform actual SU(2) lower estimate in [fixed-tail oscillator asymptotic](su2-fixed-tail-oscillator-asymptotic.md) therefore gives, for either sign,

$$
\tau_{\lambda,\chi}
\ge[3p^{2/3}-o(1)]b^{2/3}.
\tag{14}
$$

That estimate has no lattice assumption and retains all internal labels and the entire continuous internal spectrum.

Conversely, the physical level-$2p$ trial with the label (10) has actual SU(2) energy

$$
e_2(\mu)
\le\min_{s>0}\left\{\frac{\mu_1^2}{2s^2}
+2\sqrt2ps\right\}+O(b^{-1/3})
=3p^{2/3}b^{2/3}+O(b^{-1/3}).
\tag{15}
$$

The analytic trial and its error estimate apply to either weight lattice. The two outer harmonic parities in (13) put this same trial in both signed channel models. The actual exterior threshold theorem identifies their channel infima with the essential bottoms. Equations (14)–(15) prove (2).

## Global extension

The [fixed-tail global proof](su3-fixed-tail-global-exclusion.md) requires only two lattice-sensitive inputs: an actual signed threshold upper bound with its coefficient, and a neutral-graph principal lower bound at that coefficient. The upper bound is now (15). The [neutral-graph rotation obstruction](su3-neutral-graph-rotation-obstruction.md) already holds on the half-integral lattice with

$$
D_\chi=2p,
\qquad C_\chi=3p^{2/3}.
$$

Indeed every admitted graph has $N\ge m+r-4$; its even and odd cost bounds place its principal energy above the same next-even pair coefficient. There is no exceptional sign because $r\ge\tfrac12$. Every connected graph has strict excess, and a single edge attains equality only at breakup, outside a compact regular shape set.

The remaining operator inputs have no integrality premise. The pair-collision collar uses the exact threshold as its internal baseline and only needs $\tau=O(b^{2/3})$. The second-row spatial barrier uses Spin(9) to Spin(8) interlacing and the Casimir bound $b(b+6)$ on either lattice. The Cartan number form, covariant finite-band reduction, semiclassical first-order angular support, full Schur estimate, and invariant IMS gluing act on the actual signed Hilbert space independently of its weight lattice. The integral proof's parity subsequence served only to fix its possibly alternating coefficient; (2) supplies one coefficient for both half-integral signs.

Substituting these new finite inputs into that proof gives (3). Its strictly positive multiplier and the actual essential threshold then give (4). Only the missing half-integral channel construction is new; no geometric estimate is weakened or assumed in place of an actual form estimate.

## Finite angular consequence

Combining (3) with the integral theorem extends [subthreshold angular finiteness](su3-subthreshold-angular-finiteness.md) to both ordinary weight lattices. Only finitely many signed ordinary labels with $\lambda_3>4$ can carry an eigenstate at or below their own threshold, and

$$
\boxed{
\sum_{\substack{\lambda\ \mathrm{on\ either\ lattice}\,,\ \lambda_3>4\\\chi=\pm1}}
\ \sum_{0<E\le\tau_{\lambda,\chi}}
\dim\ker(H_{3,\lambda,\chi}-E)<\infty.
}
\tag{16}
$$

The established large-third-row theorem bounds $m$ for any possible exception. There are then finitely many tails on either lattice. The fixed-tail theorems bound $b$ for each, and the already two-lattice separated-first-row theorem bounds $n$ for each remaining triple. This leaves finitely many signed labels. The existing actual compact-positive point count gives the finite total physical multiplicity in (16), including eigenvalues exactly at a channel threshold.

This does not remove the finite residual set, treat ordinary $\lambda_3\le4$, or compare an exact superspin eigenvalue with its own threshold. Above-threshold embedded point spectrum remains outside the conclusion.
