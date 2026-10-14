# Rank dependence and an operator-gap replacement

## Result

This fifty-first-batch note determines a genuine rank obstruction in the nearest-stratum Hilbert--Schmidt atlas of [the global onset construction](binary-global-onset.md), and gives a concrete replacement geometry for its balanced binary channel. The obstruction is to that atlas and its localization recipe, not to the natural BFSS radius.

The positive result is that the actual binary fast vacuum at the natural radius is overwhelmingly contained in an operator-gap tube with constants independent of rank. This tube preserves the exact spectral slice, including under a fixed cone of axis changes. Its fast cutoff has exponentially small normal-charge cost. Thus the Gaussian width which defeats the nearest-stratum Hilbert--Schmidt tube does not defeat the operator-gap slice.

There is also a sharp statement about the actual weighted charge on the full gauge-physical Hilbert space:

$$
\inf\sigma_{\mathrm{ess}}\bigl((rQ_N)^*(rQ_N)\bigr)=\frac{49}{8},
\qquad N\ge2.
\tag{1}
$$

Consequently the coefficient in a global exterior weighted-charge bound cannot grow with rank. This prevents a rank-growing child Hardy coefficient from repairing the preceding collar recipe.

None of these statements proves a natural-radius bound for the actual ground state, or produces a compact full-charge trial at that radius. The remaining quantitative problem is identified after the operator-gap construction below.

## Sharp weighted threshold

Put $T_N=rQ_N$ on the closed physical weighted graph domain from [Global radial selection](binary-global-selection.md). Its essential lower threshold $49/8$ is already established there. Here is the matching upper construction using actual binary channel lifts.

For the partition $(1,N-1)$, use the orthonormal trace coordinate

$$
x=\sqrt{\frac{N-1}{N}}(c_{N-1}-c_1)\in\mathbb R^9,
\qquad r_C=|x|,
\qquad Q_C=-\frac{i}{\sqrt2}\Gamma\cdot\nabla_x.
\tag{2}
$$

The internal factor is the actual normalized zero state $\Omega_{N-1}$, with the scalar factor understood when $N=2$. Let $u$ be a constant normalized center Clifford vector and normalize $b(\omega)=C(\omega)u$ on $S^8$. In the radial convention used in the weighted Hardy proof, $A b=-4b$. For $q\in C_c^\infty((0,1))$ with $\|q\|_2=1$, define

$$
f_L(x)=r_C^{-9/2}L^{-1/2}q\!\left(\frac{\log r_C}{L}\right)b(\omega)\otimes\Omega_{N-1}.
\tag{3}
$$

Then

$$
\|f_L\|=1,
\qquad
\|r_CQ_Cf_L\|^2=\frac{49}{8}+\frac{\|q'\|_2^2}{2L^2}.
\tag{4}
$$

Indeed, the radial derivative acts on the logarithmic amplitude as $L^{-1}q'+(7/2)q$, and its cross term integrates to zero.

For fixed $L$, the accepted corrected physical lifts $I_h$ satisfy

$$
I_hf_L-J_hf_L\longrightarrow0,
\qquad
rQ_hI_hf_L-J_h(r_CQ_Cf_L)\longrightarrow0.
\tag{5}
$$

This is the weighted lift consequence already used in the forty-eighth batch; its compact physical cutoff includes the internal ground factor. Only fixed-rank, fixed-test convergence is needed. The unitary dilation

$$
(U_R\psi)(X)=R^{-D_N/2}\psi(X/R),
\qquad h=R^3,
\qquad rQ_1U_R=U_RrQ_h
\tag{6}
$$

therefore produces actual compact physical graph vectors escaping to infinity with Rayleigh quotient approaching (4). Successive dilations can give disjoint support annuli. Their charge outputs are also disjoint, so the min--max principle gives the corresponding essential upper bound. Sending $L\to\infty$ proves (1).

For $N\ge3$ the binary multiplicities are distinct. For $N=2$, the exchange involution $W$ on the center fiber satisfies $W\Gamma_iW^*=-\Gamma_i$. Choose $Wu=u$. Then $b(-\omega)=-b(\omega)=Wb(\omega)$, which is exactly the required exchange covariance; the accepted neutral fast line has no extra exchange character. Thus the construction applies on the full physical space for every $N\ge2$. It does not establish the same sharp threshold after imposing an additional even-parity or Spin(9)-singlet restriction.

In particular, every estimate valid for all exterior physical vectors,

$$
\|rQ_N\psi\|\ge c_N\|\psi\|,
\tag{7}
$$

has $c_N\le7/(2\sqrt2)$. The weighted gap above the actual zero state likewise obeys $\gamma_N\le49/8$.

## The preceding collar recipe

The forced child Hardy estimate in the fiftieth batch has the explicit applicability condition

$$
\rho\ge4R_{N-1}\tau^{-1/3}
\tag{8}
$$

in the actual $(N-1,1)$ channel. There is only one nonscalar internal block in that channel. On an annulus obtained from physical scale $R=\tau^{1/3}$, the sufficient recipe consequently requires

$$
R\ge\frac{4R_{N-1}}{\rho}.
\tag{9}
$$

Its internal collar has $\rho<1$. In contrast, the natural trace scale

$$
\mathfrak s_N=\sqrt{N^2-1}\,N^{-1/6}
\tag{10}
$$

satisfies $\mathfrak s_N/\mathfrak s_{N-1}=1+5/(6N)+O(N^{-2})$. Substituting the desired common bound $R_j=A\mathfrak s_j$ into the same sufficient recipe would require $\rho\ge4\mathfrak s_{N-1}/\mathfrak s_N\to4$. Thus that induction does not close at the natural scale, even before accounting for its other chart constants.

This is a limitation of (8), not a lower bound on the actual optimal onset. Equation (1) additionally rules out making the absorption denominator $c_{N-1}-1/\sqrt2$ grow with rank: it is at most $5/(2\sqrt2)$.

## Reach of a balanced stratum

There is a separate, explicit geometric loss in the nearest-stratum atlas. Take odd $N=2m+1\ge3$ and the unit commuting tuple with only its ninth matrix nonzero,

$$
X_9=\operatorname{diag}(aI_m,0,-aI_m),
\qquad a=(2m)^{-1/2}.
\tag{11}
$$

Its exact Hilbert--Schmidt distance to the cone $\mathcal C_{\le2}$ of commuting tuples with at most two joint centers is

$$
\operatorname{dist}(X,\mathcal C_{\le2})=\frac1{\sqrt{N+1}}.
\tag{12}
$$

There are two distinct nearest points, both in the same unordered multiplicity stratum $(m,m+1)$: assign the zero eigenvalue to the negative cluster, or assign it to the positive cluster. Their ninth matrices are

$$
Y_L=\operatorname{diag}\!\left(aI_m,-\frac{ma}{m+1}I_{m+1}\right),
\qquad
Y_R=\operatorname{diag}\!\left(\frac{ma}{m+1}I_{m+1},-aI_m\right).
\tag{13}
$$

Both have squared norm $N/(N+1)$, and $\|Y_L-Y_R\|^2=4N/(N+1)^2$.

To prove optimality, fix a rank-$k$ cluster projector $P$. The best two-center approximation is the block-scalar conditional average; the other eight matrices remain zero. The norm captured from $X_9$ is

$$
\frac{N}{k(N-k)}\bigl(\operatorname{Tr}(PX_9)\bigr)^2.
\tag{14}
$$

For $k\le m$, the largest possible absolute trace is $ka$, by the variational principle for the ordered eigenvalues. The resulting value $Nka^2/(N-k)$ increases with $k$ and is maximal at $k=m$. Complementary ranks give the same bound. The maximum is $N/(N+1)$, attained by precisely the two assignments in (13), proving (12).

Rescale this picture by $\sqrt{(N+1)/N}$. Its two nearest stratum points then have unit norm and its nearest-point ambiguity occurs at distance $N^{-1/2}$. A uniform nearest-stratum normal tube around the balanced unit two-center stratum therefore has radius at most $N^{-1/2}$. This happens within one multiplicity stratum, not just at a transition between different partition types.

## Actual fast width

Now take a unit two-center tuple of multiplicities $m,m+1$ with its center direction along the ninth spatial axis. Write $\ell=m+1$. The center gap and real fast dimension are

$$
\delta=\sqrt{\frac{N}{m\ell}},
\qquad d_f=16m\ell=4(N^2-1).
\tag{15}
$$

In the exact axis slice there are eight complex rectangular matrices $Z_i\in\mathbb C^{m\times\ell}$,

$$
z_i=\begin{pmatrix}0&Z_i\\ Z_i^*&0\end{pmatrix},
\quad 1\le i\le8,
\qquad z_9=0,
\qquad |z|^2=2\sum_{i=1}^8\operatorname{Tr}(Z_i^*Z_i).
\tag{16}
$$

The actual normalized fast vacuum of the normal charge has flat-coordinate probability density proportional to

$$
\exp(-\tau\delta|z|^2)
=\exp\!\left(-2\tau\delta\sum_{i,a,b}|(Z_i)_{ab}|^2\right).
\tag{17}
$$

Its neutral even fermion factor has norm one. Thus the entries are independent circular complex Gaussians with $\mathbb E|(Z_i)_{ab}|^2=(2\tau\delta)^{-1}$.

At physical radius $R=A\mathfrak s_N$, with $\tau=R^3$, two useful identities are exact:

$$
\tau\delta^3=8A^3N,
\qquad
\mathbb E|z|^2=\frac{8m\ell}{\tau\delta}=A^{-3}.
\tag{18}
$$

For a nearest-stratum tube of Hilbert--Schmidt radius $\beta/\sqrt N$, set $u=\beta^2A^3/N$. The gamma lower-tail estimate gives, when $u<1$,

$$
\mathbb P\!\left\{|z|\le\frac\beta{\sqrt N}\right\}
\le\bigl(ue^{1-u}\bigr)^{2(N^2-1)}
\le\left(\frac{e\beta^2A^3}{N}\right)^{2(N^2-1)}.
\tag{19}
$$

For completeness, apply the exponential Markov inequality to the gamma variable $\tau\delta|z|^2$, of shape $d_f/2$, and optimize the negative exponential parameter at $u^{-1}-1$. At fixed $A,\beta$, (19) is $\exp[-2N^2\log N+O_{A,\beta}(N^2)]$. Retaining a fixed positive vacuum fraction in such a tube would require $A\gtrsim N^{1/3}$, or $R\gtrsim N^{7/6}$.

This concerns the actual normal vacuum and the specific nearest-stratum tube. It does not claim that the actual ground state's conditional fast distribution is exactly (17), and does not imply an $N^{7/6}$ lower bound on its radius.

## Operator-gap capture

The same actual vacuum has a different behavior in operator norm. For a fixed pair of complex unit vectors $u,v$, the scalar $u^*Z_iv$ is a circular Gaussian with

$$
\mathbb P\{|u^*Z_iv|\ge t\}=e^{-2\tau\delta t^2}.
\tag{20}
$$

Choose $1/4$-nets of the complex unit spheres, with cardinalities at most $9^{2m}$ and $9^{2\ell}$. The operator norm is at most twice the maximum over the two nets. A union bound over the eight matrices yields

$$
\mathbb P\!\left\{\max_i\|Z_i\|_{\mathrm{op}}\ge t\right\}
\le8\exp\!\left(2N\log9-\frac{\tau\delta t^2}{2}\right).
\tag{21}
$$

Use the gauge- and transverse-rotation-invariant norm

$$
F(z)=\max\left\{
\left\|\sum_iZ_iZ_i^*\right\|_{\mathrm{op}}^{1/2},
\left\|\sum_iZ_i^*Z_i\right\|_{\mathrm{op}}^{1/2}
\right\}.
\tag{22}
$$

It is the maximum of the horizontal and vertical concatenation operator norms. It obeys

$$
\sup_{v\in S^7}\left\|\sum_iv_iZ_i\right\|_{\mathrm{op}}
\le F(z)
\le\left(\sum_i\|Z_i\|_{\mathrm{op}}^2\right)^{1/2},
\qquad \operatorname{Lip}_{\mathrm{HS}}F\le1.
\tag{23}
$$

The same tube also controls the ambient radius. Taking traces of the two positive matrices in (22) gives

$$
F(z)\le\theta\delta
\quad\Longrightarrow\quad
|z|^2\le2\min(m,\ell)\theta^2\delta^2.
\tag{23a}
$$

For the balanced split the right side is $2N\theta^2/\ell\le4\theta^2$. Thus this operator tube has bounded Hilbert--Schmidt width independent of rank, although it is much wider than the nearest-stratum tube in (19).

Equations (18) and (21) now give the uniform relative-gap estimate

$$
\boxed{
\mathbb P\{F(z)>\theta\delta\}
\le8\exp\!\left[N\left(2\log9-\frac{A^3\theta^2}{2}\right)\right].
}
\tag{24}
$$

For any fixed small $\theta>0$, a sufficiently large fixed $A$ makes the right side exponentially small in $N$. The typical operator width is $O(A^{-3/2}\delta)$ even though the Hilbert--Schmidt width is $A^{-3/2}$. Since $\delta\asymp N^{-1/2}$, the operator tube retains almost all the fast vacuum at the natural trace radius.

This is not peculiar to odd balanced multiplicities. For any binary split $m+\ell=N$, the same proof holds with $\delta=\sqrt{N/(m\ell)}$ and

$$
\tau\delta^3=A^3N\left(\frac{N^2-1}{m\ell}\right)^{3/2}\ge cA^3N.
\tag{25}
$$

Thus a fixed large $A$ gives a common exponential operator-gap capture estimate for every binary multiplicity. The balanced split gives its least favorable scaling.

## Normal-charge cutoff

Let $\chi$ be a fixed Lipschitz function equal to one on $[0,1/2]$ and zero on $[1,\infty)$. Multiply the normal vacuum $J$ by $\chi(F/(\theta\delta))$ and normalize. Its lost norm is bounded by the version of (24) with $\theta/2$. Choose $A$ so that

$$
\frac{A^3\theta^2}{8}-2\log9\ge c>0.
\tag{26}
$$

The cutoff is invariant under the residual block gauge group and transverse spatial rotations, and preserves fermion parity. Since every selected normal charge annihilates $J$, its charge on the cutoff vacuum is exactly the Clifford gradient of the cutoff. The normal-charge energy in scaled coordinates is consequently at most

$$
C\theta^{-2}\delta^{-2}e^{-cN}.
\tag{27}
$$

In original coordinates it is divided by $R^2$. For the balanced odd split, $R^2\delta^2=4A^2N^{2/3}$, so the bound is

$$
C\theta^{-2}A^{-2}N^{-2/3}e^{-cN}.
\tag{28}
$$

The estimates hold for Lipschitz cutoffs by the closed normal-charge form, or by invariant smooth approximation. This is a normal-fiber construction; the full interacting charge contains additional rows that are not estimated by (27).

## Exact spectral slice

The operator tube has actual spectral geometry with constants independent of rank. Let

$$
B=\operatorname{diag}(c_+I_m,c_-I_\ell),
\qquad \delta=c_+-c_->0,
\qquad \|E\|_{\mathrm{op}}\le\delta/4.
\tag{29}
$$

The two spectral groups of $B+E$ remain separated by at least $\delta-2\|E\|_{\mathrm{op}}$. Its rank-$m$ projector is the Riesz integral around the fixed circle $|\zeta-c_+|=\delta/2$. Resolvent differentiation gives

$$
\|D^kP(E)[H_1,\ldots,H_k]\|_{\mathrm{op}}
\le2^{2k+1}k!\delta^{-k}\prod_j\|H_j\|_{\mathrm{op}},
\qquad k\ge1.
\tag{30}
$$

The same bound holds in Hilbert--Schmidt norm if any one input is measured in that norm and all other inputs in operator norm. The resolvent identity also gives

$$
\|P(E)-P_0\|_{\mathrm{op}}\le4\|E\|_{\mathrm{op}}/\delta.
\tag{31}
$$

For $\|E\|_{\mathrm{op}}\le\delta/16$, the direct rotation

$$
U=S\bigl(1-(P-P_0)^2\bigr)^{-1/2},
\qquad S=PP_0+(1-P)(1-P_0)
\tag{32}
$$

satisfies $UP_0U^*=P$, $\|U-1\|_{\mathrm{op}}\le C\|E\|_{\mathrm{op}}/\delta$, and corresponding mixed-norm derivative bounds. All constants here are independent of $m,\ell$. The absolute derivative scale still contains $\delta^{-k}$; the claim of uniformity is relative to the actual gap.

In the exact axis slice of (16), $z_9=0$. If the child ninth matrices have operator norm at most $\epsilon\delta$, the ninth spectral gap is at least $(1-2\epsilon)\delta$, regardless of the size of the other eight fast coordinates. Those coordinates do not perturb the separating-axis projector.

## Axis change and child perturbation

There is a uniform neighborhood of axis changes as well. Put the original scalar center along the ninth axis. Assume the child tuple has $\left(\sum_i\|w_i\|_{\mathrm{op}}^2\right)^{1/2}\le\epsilon\delta$ and $F(z)\le\theta\delta$. Let a new axis make angle $\alpha$ with the ninth axis and set $t=\cos\alpha\ge c_0>0$, $s=|\sin\alpha|$. In the original two-block decomposition its matrix has diagonal groups

$$
A=t c_+I+w_e^+,
\qquad D=t c_-I+w_e^-,
\tag{33}
$$

whose separation is $g_0\ge\delta(t-2\epsilon)$, and off-diagonal part $F_e$ with $\|F_e\|_{\mathrm{op}}\le\theta\delta s$. The exact new spectral gap is at least

$$
\delta(t-2\epsilon-2\theta s).
\tag{34}
$$

When $\|F_e\|_{\mathrm{op}}\le g_0/4$, the graph operator $Z$ for the new upper spectral subspace solves

$$
ZA-DZ=F_e-ZF_e^*Z,
\qquad
\|Z\|_{\mathrm{op}}\le\frac{2\|F_e\|_{\mathrm{op}}}{g_0}.
\tag{35}
$$

The inverse of the Sylvester map $Z\mapsto ZA-DZ$ has norm at most $g_0^{-1}$ in both operator and Hilbert--Schmidt norms: its semigroup integral has integrand norm at most $e^{-g_0t}$. Contraction on the ball in (35) proves the bound. The resulting direct rotation has off-diagonal part $O_{c_0}(\theta s)$ and diagonal deviation $O_{c_0}(\theta^2s^2)$.

For each original spatial component, conjugation therefore changes the diagonal block by at most

$$
C\left(\delta\|Z\|_{\mathrm{op}}^2+
\|z_i\|_{\mathrm{op}}\|Z\|_{\mathrm{op}}\right).
\tag{36}
$$

After taking out its new block trace, the resulting child tuple obeys

$$
\|w'\|_{\mathrm{op},2}
\le\delta\bigl(\epsilon+C_{c_0}\theta^2s\bigr).
\tag{37}
$$

The center shifts have the same $O_{c_0}(\theta^2\delta s)$ bound. For the ninth component, $z_9=0$ improves the shift to $O_{c_0}(\theta^2\delta s^2)$. These constants involve only the fixed number nine of spatial components and the axis cone; they do not grow with matrix rank.

Projectors are gauge-covariant. The direct rotation is a canonical local gauge choice near $P_0$ and is equivariant under its block stabilizer, so the associated slice maps preserve the Gauss-law construction. This does not assert a single global frame over the full Grassmannian. Gauge translates and the associated bundle supply the global covariant object.

The mixed Schatten estimates also show that the first Hilbert--Schmidt derivative of this block-coordinate map is uniformly bounded on the relative operator tube: its commutator terms contain $\|X_i\|_{\mathrm{op}}/\delta=O(1)$. This coordinate statement is useful, but it is not a bound on the complete physical charge after transforming its measure and fermion representation.

There is a global scalar cutoff on this fixed spectral-window domain without choosing a frame. Set $P=P(X_9)$ and $Z_i=P X_i(1-P)$, and define $F$ by (22) as operators on the two spectral ranges. This scalar is gauge invariant and transverse-rotation invariant. On the relative operator tube, differentiating $Z_i$ in a Hermitian tuple direction $H$ gives

$$
\|DZ_i[H]\|_{\mathrm{HS}}
\le\|H_i\|_{\mathrm{HS}}
+2\|X_i\|_{\mathrm{op}}\|DP[H_9]\|_{\mathrm{HS}}
\le\|H_i\|_{\mathrm{HS}}+C\|H_9\|_{\mathrm{HS}}.
\tag{38}
$$

Here $1\le i\le8$, and the gap cancels between $\|X_i\|_{\mathrm{op}}=O(\delta)$ and the projector derivative. It follows that $F$ is locally Lipschitz in the ambient Hilbert--Schmidt metric with a rank-independent constant. A cutoff in $F/(\theta\delta)$, with the reference gap fixed on this window, therefore has actual ambient IMS coefficient at most $C(\theta\delta)^{-2}$. No dimension factor from summing a coordinate atlas is needed for this scalar cutoff. The same argument applies to the intrinsic block-traceless compressions; normalized block traces do not introduce a rank factor in their Hilbert--Schmidt derivative. These statements concern invariant scalar cutoffs and coordinate maps, leaving fermionic transport as a separate issue.

## Remaining rank estimate

The new tube has two properties which the preceding nearest-stratum construction lacks: it keeps almost all of the actual normal vacuum at $R=A\mathfrak s_N$, and it permits exact gap-preserving changes of separating axis with uniform relative operator geometry. Equations (24), (28), and (34)--(37) are a concrete positive replacement mechanism.

The next estimate must concern the full physical charge in this geometry. A uniform bound for a matrix projector does not itself bound the sum of its many charge rows, the logarithmic Jacobian, or the fermionic gauge generator. Likewise, normal-vacuum capture is not a theorem that every actual low-energy vector has a small complementary normal component at the natural radius. Child operator confinement and the transition between different clusterings must still be derived from the actual charge without inserting the old Hilbert--Schmidt nearest-point collar. These are the missing quantitative steps; no atom or natural-radius ground-state conclusion follows yet.

The density issue already has an explicit large coefficient at the scalar binary point: the axis orbit Jacobian is $j=\delta^{2m\ell}$. If $x$ is the normalized trace center radius, then $\delta=\sqrt{N/(m\ell)}x$, and $|\partial_x\log j|=2m\ell/|x|$, of order $N^2$ in the balanced case. Its cancellations in the actual charge must therefore be retained. The unitary norm of a fermionic gauge transformation is one, but its infinitesimal full-Fock generator can have norm $O(N^2\|K\|_{\mathrm{op}})$. The relative-gap matrix bounds alone do not control these two quantities.

Moreover, the ambient cutoff coefficient in (38) is of order $N/\theta^2$ at a balanced normalized center. The sharp binary weighted coefficient in (1) is only of order one. Its absorption on arbitrary slow states consequently still requires a bound on the actual transition mass. The exponentially small transition mass proved here is for the normal vacuum; an analogous actual-packet or child operator-cutoff capture estimate remains open.

## Source and scope

The accepted inputs are the actual corrected lifts and neutral fast line from the supplied manuscript's [lift construction](../input/openai/threshold-bound-state/sections/05-lifts.tex) and [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), the weighted essential lower bound from [the forty-eighth batch](binary-global-selection.md), and the explicit collar recipe from [the fiftieth batch](binary-global-onset.md). The matching essential upper construction, balanced reach calculation, Gaussian operator capture and relative-gap slice estimates are the new derivations recorded here. No external literature search, source modification, or numerical test is used in this batch.

## Fifty-second-batch continuation

The [actual operator-cylinder capture theorem](binary-operator-capture.md) now controls physical graph vectors under an ordered axis gap and a diagonal-child operator bound, without a normal-vacuum or fast-width premise. Its complete Cartesian sixteen-charge Ward identity gives a tail bounded by $Ce^{-c_L\tau\theta^2\delta^3}M+Cq_\tau/(\tau^2\theta^2\delta^4)$. At balanced natural scaling the fast-cutoff IMS energy coefficient is $O(A^{-6}\theta^{-4}N^{-2})$. A Haar version removes the initial narrow spectral-window hypothesis. Actual child-cylinder confinement and global natural-radius onset remain open.
