# A local count from global charge propagation

Status: a conditional upper bound on the 256th physical Dirichlet level from one low level that persists at positive mass scale across a wide annulus. The proof uses the accepted global closed charge algebra, finite propagation, and an exact finite Clifford orbit. It avoids the ball coefficient bound $B_NR$ and does not require a lower-cluster gap. Written 2026-10-12. The derivation has not received a separate independent review.

## Result

Let $H_N$ be the global physical BFSS Hamiltonian in the canonical normalization, and let $\lambda_j(R)$ be the ordered eigenvalues, with multiplicity, of its physical Dirichlet realization on $B_R$. Consider a sequence of ranks and radii $R_0<R_1$, and put $L=R_1-R_0$. Assume

$$
\frac{L}{\sqrt N}\longrightarrow\infty,
\qquad
\frac aN\leq\lambda_j(R_1)
\leq\lambda_j(R_0)\leq\frac bN,
\qquad 0<a\leq b<\infty.
\tag{1}
$$

Here $j=j_N$ may vary with $N$; the useful case is $1\leq j_N\leq255$. The constants in the proof are independent of this index. Then

$$
\boxed{\limsup_{N\to\infty}N\lambda_{256}(R_1)\leq b.}
\tag{2}
$$

More explicitly, for every fixed $B>b$ there are constants $C,C_M$ depending on $a,b,B$ and fixed scalar cutoff functions, but not on $N$ or the BFSS matrix-potential bound, such that for all sufficiently large $N$,

$$
\boxed{
\lambda_{256}(R_1)
\leq
\frac{B/N+C/L^2}
 {1-C_M(1+L/\sqrt N)^{-2M}}
\quad\text{for every fixed }M>0.
}
\tag{3}
$$

The denominator is positive at sufficiently large rank. At $R_i=C_i s_N$ with $s_N\asymp N^{5/6}$ and fixed $C_1>C_0$, the additive cutoff error in $N\lambda_{256}$ is $O(N^{-2/3})$. The statement with limiting coefficient $b$ follows by taking any fixed $B>b$ and then decreasing $B$ to $b$; equation (3) does not assert constants uniform as $B\downarrow b$.

Thus a single level among the first 255 cannot remain in a fixed positive mass window across this annulus while the 256th outer-ball level stays a fixed amount above that window. No supposition about a gap between neighboring low levels is needed. The conclusion is a Dirichlet count; it does not assert the existence of a global positive eigenvalue or spectral atom.

## Global operator

The input authority is recorded in [the input register](../input/README.md). The accepted threshold manuscript, [section 2, `prop:square`, `lem:domains`, and `alg:symbol`](../input/openai/threshold-bound-state/sections/02-algebra.tex), supplies self-adjoint global physical charges $Q_v$ for every real unit spinor $v$, a common graph domain, and

$$
\|Q_vu\|^2=q_H[u],
\qquad
Q_v^2=H,
\qquad
\|[Q_v,\chi](x)\|_{\mathrm{op}}
=\frac{|\nabla\chi(x)|}{\sqrt2}.
\tag{4}
$$

The square equality follows from uniqueness of the nonnegative operator associated with the common closed form. Each $Q_\alpha$ therefore strongly commutes with $H=Q_\alpha^2$. On a spectral band $[\varepsilon,M]\subset(0,\infty)$, the charges are bounded and polarization of $Q_v^2=H$ gives the exact anticommutator relation there. Consequently the bounded operators

$$
S_\alpha=Q_\alpha H^{-1/2}
\quad\text{on }\mathcal H_+=\mathbf1_{(0,\infty)}(H)\mathcal H
\tag{5}
$$

are self-adjoint involutions satisfying $\{S_\alpha,S_\beta\}=2\delta_{\alpha\beta}I$, and commute with every spectral function of $H$. They can be obtained first on bounded positive bands and then extended to $\mathcal H_+$. The proof below uses these global operators; it never applies a second minimal ball charge to a Dirichlet superpartner.

Radial scalar cutoffs preserve the physical gauge-invariant Hilbert space. Zero extension of a Dirichlet form vector lies in the global form domain and preserves its form value. These facts identify all compactly supported form vectors used below with their physical Dirichlet counterparts.

## Propagation and localization

The wave group $e^{itQ_\alpha}$ has propagation speed at most $1/\sqrt2$, uniformly in $N$. One direct proof uses a bounded real Lipschitz distance function $\rho$ and the commutator in (4). Conjugating by $e^{s\rho}$ and differentiating the squared norm gives

$$
\|e^{s\rho}e^{itQ_\alpha}e^{-s\rho}\|
\leq e^{s|t|/\sqrt2}
\quad\text{if }|\nabla\rho|\leq1.
\tag{6}
$$

For two supports separated by $d$, choose $\rho$ equal to zero on the first support and at least $d$ on the second. Equation (6) bounds the transfer by $e^{-s(d-|t|/\sqrt2)}$. Sending $s\to\infty$ proves vanishing when $d>|t|/\sqrt2$. Smooth approximation establishes the Lipschitz version. The smooth Hermitian multiplication term in $Q_\alpha$ commutes with the weight, so it does not enter this estimate. Equivalently one can apply this argument to the full ambient charge and then restrict to the commuting gauge projection.

For a fixed $h\in C_c^\infty(\mathbb R)$,

$$
h(\sqrt NQ_\alpha)
=\frac1{2\pi}\int_{\mathbb R}\widehat h(t)
e^{it\sqrt NQ_\alpha}\,dt.
\tag{7}
$$

Truncating the integral to $|t|\leq T$ gives an operator of propagation at most $T\sqrt{N/2}$ and an operator-norm error $O_M((1+T)^{-M})$ for every $M>0$. It follows that a product of any fixed number of such operators, applied to a unit vector supported in $B_{R_0}$, has norm outside $B_{R_0+L/3}$ at most

$$
\epsilon_N=C_M(1+L/\sqrt N)^{-M}.
\tag{8}
$$

To see the product assertion without assuming commutation, truncate each integral at a fixed fraction of $L/\sqrt N$ divided by the number of factors. The truncated product has the required support; telescoping its difference from the exact product gives (8). Constants may depend on the fixed scalar functions and the number of factors.

Choose a radial $0\leq\chi\leq1$ equal to one on $B_{R_0+L/3}$, supported in $B_{R_0+2L/3}$, with $|\nabla\chi|\leq C/L$. A global vector $w$ in a spectral band $[0,E]$ belongs to $D(H)$. The exact IMS identity gives

$$
q_H[\chi w]
=\operatorname{Re}\langle Hw,\chi^2w\rangle
+\frac12\|\nabla\chi\,w\|^2
\leq(E+C/L^2)\|w\|^2.
\tag{9}
$$

Only the scalar kinetic principal part $-\Delta/2$ contributes to the cutoff term. In particular, (9) does not require a bound on the Yukawa multiplication term or on an energy-weighted spatial tail.

## Removal of the global low-energy component

Let $U$ be the span of the first $j$ inner-ball eigenvectors, extended by zero to the full space. Equation (1) gives

$$
\dim U=j,\qquad q_H[u]\leq\frac bN\|u\|^2
\quad(u\in U).
\tag{10}
$$

Let $Z$ be the span of the first $j-1$ outer-ball eigenvectors, with $Z=\{0\}$ if $j=1$. On the orthogonal complement of $Z$, the outer Dirichlet form is at least $a/N$ times the squared norm.

Choose fixed constants $0<a_0<a_1<a$, and a smooth scalar function $f_0$ with $0\leq f_0\leq1$, equal to one on $[0,a_0]$ and zero on $[a_1,\infty)$. Select a unit vector $u\in U$ satisfying the $j-1$ linear constraints

$$
Z\chi f_0(NH)u=0,
\qquad z_0=f_0(NH)u.
\tag{11}
$$

Such a vector exists by dimension. Here and below a subspace symbol such as $Z$ in an operator expression denotes its orthogonal projection. The function $h_0(s)=f_0(s^2)$ is smooth and compactly supported, so (8) applies to $z_0=h_0(\sqrt NQ_1)u$. In particular,

$$
\|\chi z_0\|^2
\geq\|z_0\|^2-\epsilon_N^2.
$$

Since $z_0$ has global spectral support in $[0,a_1/N]$, (9), (11), and outer-ball min--max imply

$$
\frac aN(\|z_0\|^2-\epsilon_N^2)
\leq\frac aN\|\chi z_0\|^2
\leq q_H[\chi z_0]
\leq\left(\frac{a_1}N+\frac C{L^2}\right)\|z_0\|^2.
$$

Thus

$$
\boxed{
\left(a-a_1-\frac{CN}{L^2}\right)\|z_0\|^2
\leq a\epsilon_N^2,
\qquad
\|\mathbf1_{[0,a_0/N]}(H)u\|\leq\|z_0\|=O(\epsilon_N).
}
\tag{12}
$$

The parenthesis is positive for large $N$ by (1). This is the step that removes the global near-zero obstruction. It does not require global zero-state uniqueness or a global spectral gap; it uses the finite outer-ball count below $a/N$ and the extra inner direction.

## A positive global band

Fix $b<b'<B$, and choose $0\leq f\leq1$ smooth, equal to one on $[a_0,b']$, with compact support in $(a_0/2,B)$. Set

$$
z=f(NH)u.
$$

The upper form bound in (10) gives

$$
\|\mathbf1_{[b'/N,\infty)}(H)u\|^2\leq\frac b{b'}.
$$

Together with (12), this yields

$$
\boxed{
\|z\|^2\geq1-\frac b{b'}-O(\epsilon_N^2)\geq c>0
}
\tag{13}
$$

for all large $N$, where $c$ is independent of $N$. The vector $z$ belongs to the positive global spectral band $[a_0/(2N),B/N]$.

Every signed Clifford monomial $U_g$ in the sixteen $S_\alpha$ also places $U_gz$ in that band. To apply (8), choose a smooth $\psi$ supported in a fixed compact subset of $(0,\infty)$ and equal to one on $\operatorname{supp}f$. On this band one can insert $\psi(NH)$ after every $S_\alpha$, obtaining

$$
S_\alpha\psi(NH)
=h_\alpha(\sqrt NQ_\alpha),
\qquad
h_\alpha(s)=\operatorname{sign}(s)\psi(s^2)\in C_c^\infty(\mathbb R).
\tag{14}
$$

Each monomial has at most sixteen distinct factors, and $f(NH)=f((\sqrt NQ_1)^2)$ supplies one more. Equations (8) and (14) therefore imply, simultaneously for every monomial,

$$
\|\sqrt{1-\chi^2}\,U_gz\|\leq\epsilon_N.
\tag{15}
$$

This avoids a nonlocal unfiltered sign operation near zero: the signed charges are only applied after the positive spectral band has been selected.

## A finite Clifford subspace

Let $G$ be the finite group of formal signed Clifford monomials, and define the positive finite-rank operator

$$
A=\frac1{|G|}\sum_{g\in G}|U_gz\rangle\langle U_gz|.
\tag{16}
$$

Conjugation by every $S_\alpha$ permutes the summands, so $A$ commutes with all sixteen generators. The signs give repeated rank-one terms, hence

$$
\operatorname{rank}A\leq2^{16},
\qquad \operatorname{Tr}A=\|z\|^2,
\qquad t:=\|A\|\geq\frac c{2^{16}}.
\tag{17}
$$

The eigenspace $W=\ker(A-tI)$ is nonzero, finite dimensional, invariant under all $S_\alpha$, and contained in the global band $[a_0/(2N),B/N]$. Its dimension is divisible by 256. For an elementary proof, the eight commuting self-adjoint involutions $J_k=iS_{2k-1}S_{2k}$ give $2^8$ joint sign sectors on $W$. The generator $S_{2k-1}$ flips the $k$th sign and preserves the other seven, so all sectors have equal dimension. In particular,

$$
\dim W\geq256.
\tag{18}
$$

For any unit $w\in W$, positivity of $A-t|w\rangle\langle w|$ and (15) give

$$
\begin{aligned}
t\|\sqrt{1-\chi^2}\,w\|^2
&\leq\operatorname{Tr}((1-\chi^2)A)\\
&=\frac1{|G|}\sum_{g\in G}
\|\sqrt{1-\chi^2}\,U_gz\|^2
\leq\epsilon_N^2.
\end{aligned}
$$

Therefore

$$
\|\chi w\|^2\geq
\left(1-\frac{2^{16}}c\epsilon_N^2\right)\|w\|^2
\quad(w\in W).
\tag{19}
$$

For large $N$, multiplication by $\chi$ is injective on $W$. Its image lies in the outer Dirichlet form domain. Equations (9) and (19) give a subspace of dimension at least 256 on which

$$
\frac{q_H[\chi w]}{\|\chi w\|^2}
\leq
\frac{B/N+C/L^2}{1-(2^{16}/c)\epsilon_N^2}.
\tag{20}
$$

The Dirichlet min--max principle proves (3), and then (2).

## Scope

The result complements [the exact finite-compression leakage theorem](core-clifford-compression.md) and [the boundary transfer estimate](core-boundary-transfer.md). Those statements concern the actual minimal-charge image on one ball. The present construction instead filters the global charge algebra into a positive energy band and cuts the resulting finite Clifford subspace off inside a larger ball. Its quantitative input is the available spatial collar, not a normal-trace estimate.

For a single lower direction, the hypothesis is simply

$$
\lambda_2(R_0)\leq b/N,
\qquad \lambda_2(R_1)\geq a/N>0.
$$

It produces at least 256 total outer-ball levels below $(b+o(1))/N$. It does not by itself produce 256 levels in addition to the first lower direction, nor identify a massive spectral packet of exactly divisible dimension. Such stronger statements require control of overlap with the lower outer-ball subspace or a suitable comparison of entire spectral projections.

The positive lower endpoint in (1) is material. Without it, the chosen inner vectors might be almost entirely in a global spectral region $o(1/N)$, and a normalized charge filter on that region could need propagation distances larger than the available collar. Equation (12) is the precise mechanism by which persistence of a positive Dirichlet level prevents that obstruction here. If the level drops to zero on the mass scale before the outer radius, this theorem alone gives no conclusion at the claimed threshold.

The estimate is also valid with a general energy scale $e_N>0$ in place of $1/N$, provided $L\sqrt{e_N}\to\infty$ and $ae_N\leq\lambda_j(R_1)\leq\lambda_j(R_0)\leq be_N$. The same proof then yields $\limsup\lambda_{256}(R_1)/e_N\leq b$.
