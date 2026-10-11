# Fermion seed Casimir identity

Date: 2026-10-12. Status: exact finite-dimensional CAR derivation, not independently reviewed. This concerns constant fermion trial vectors and supplies no binding inequality by itself.

## Result

Let $d=N^2-1$, with the specified trace-normalized color structure constants satisfying $f_{abc}f_{a'bc}=2N\delta_{aa'}$. On the Clifford module of $16d$ real fermions,

\[
\{\theta_\alpha^a,\theta_\beta^b\}=\delta^{ab}\delta_{\alpha\beta},
\qquad
B_i^a=\frac i2 f_{abc}\theta_\alpha^b\Gamma^i_{\alpha\beta}\theta_\beta^c.
\]

Let $P$ project onto the full SO($d$)-invariant fermion subspace, where SO($d$) acts on the color index. This subspace consists of gauge singlets because the adjoint SU($N$) action is a subgroup of SO($d$). Let $C_9$ be the fermionic Spin(9) Casimir, normalized to have value eight on its vector representation. Then the proposed formula is an exact compressed-operator identity:

\[
\boxed{
P\sum_{a,i}(B_i^a)^2P
=\left[48Nd-\frac{8N}{d-1}(C_9-18d)\right]P.
}
\tag{1}
\]

In particular it holds for all SO($d$)-invariant states, including non-Gaussian states and every multiplicity space. No coherent-state expectation or Gaussian reconstruction argument is used.

For an exact Spin(9) type $\lambda$ in this subspace, put

\[
c_9(\lambda)=\sum_{j=1}^4\lambda_j(\lambda_j+9-2j).
\]

Every normalized constant seed of that type has the same summed Yukawa-square expectation:

\[
\boxed{
S_\lambda=48Nd-\frac{8N}{d-1}\bigl(c_9(\lambda)-18d\bigr).
}
\tag{2}
\]

The compression is essential. The uncompressed operator need not preserve SO($d$) invariants, and (1) does not determine individual $B_i^aB_j^b$ matrix elements or higher Yukawa moments.

## Color average

For $b<c$ write

\[
T_i^{bc}=i\theta^b\Gamma^i\theta^c,
\qquad B_i^a=\sum_{b<c}f_{abc}T_i^{bc}.
\]

The quadratic form $K_{bc,de}=\sum_a f_{abc}f_{ade}$ on $\Lambda^2\mathbb R^d$ has trace $Nd$. For the BFSS dimensions $d=3,8,15,\ldots$, this color two-form representation is irreducible. Its SO($d$) average is consequently

\[
\operatorname{Av}_{SO(d)}K=\frac{2N}{d-1}I.
\]

An invariant vector is fixed by every averaging unitary, so

\[
P\sum_{a,i}(B_i^a)^2P
=\frac{2N}{d-1}P\mathcal T P,
\qquad
\mathcal T=\sum_{b<c}\sum_{i=1}^9(T_i^{bc})^2.
\tag{3}
\]

The rest of the derivation is a universal Clifford identity independent of the color Lie bracket.

## Commuting Casimir identity

Define the Hermitian generators

\[
L_{bc}=i\sum_\alpha\theta_\alpha^b\theta_\alpha^c,
\qquad
S_{\alpha\beta}=i\sum_a\theta_\alpha^a\theta_\beta^a,
\]

for $b<c$ and $\alpha<\beta$. They generate the commuting color SO($d$) and spin-label Spin(16) actions. Set

\[
C_d=\sum_{b<c}L_{bc}^2,
\qquad C_{16}=\sum_{\alpha<\beta}S_{\alpha\beta}^2.
\]

Let $S^{(b)}_{\alpha\beta}=i\theta_\alpha^b\theta_\beta^b$ for $\alpha<\beta$. A single color Clifford module has

\[
\sum_{\alpha<\beta}(S^{(b)}_{\alpha\beta})^2=120/4=30.
\]

Direct CAR reordering gives

\[
L_{bc}^2
=4-2\sum_{\alpha<\beta}
S^{(b)}_{\alpha\beta}S^{(c)}_{\alpha\beta}.
\]

Summing pairs and comparing with the expansion of $C_{16}$ yields the exact full-module identity

\[
\boxed{C_{16}+C_d=2d(d+14).}
\tag{4}
\]

Thus $C_{16}=2d(d+14)$ on SO($d$) invariants. This step does not require a classification of that invariant space.

## Gamma contraction

Use the real skew gamma monomials $\Gamma_A$ of ranks two and three. They are an orthogonal basis of $\mathfrak{so}(16)$, with

\[
\sum_{\alpha<\beta}(\Gamma_A)_{\alpha\beta}
(\Gamma_{A'})_{\alpha\beta}=8\delta_{AA'}.
\]

For one color define

\[
R_A^{(b)}=
\sum_{\alpha<\beta}(\Gamma_A)_{\alpha\beta}
S^{(b)}_{\alpha\beta}.
\]

For rank two, $R_{ij}^{(b)}=2J_{ij}^{(b)}$ in the rotation normalization of [threshold Section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex). Completeness gives

\[
\sum_A R_A^{(b)}R_A^{(c)}
=8\sum_{\alpha<\beta}S^{(b)}_{\alpha\beta}S^{(c)}_{\alpha\beta}.
\tag{5}
\]

The elementary gamma conjugation formula is

\[
\sum_{i=1}^9\Gamma^i\Gamma_A\Gamma^i
=(-1)^{|A|}(9-2|A|)\Gamma_A.
\]

Its eigenvalues on the two skew-matrix components are $5$ for rank two and $-3$ for rank three. Expanding $(T_i^{bc})^2$ and using $\theta_\alpha^b\theta_\gamma^b=\delta_{\alpha\gamma}/2-iS^{(b)}_{\alpha\gamma}$, with the latter extended antisymmetrically, gives

\[
\begin{aligned}
\sum_i(T_i^{bc})^2
&=36-\frac14\left[
5\sum_{|A|=2}R_A^{(b)}R_A^{(c)}
-3\sum_{|A|=3}R_A^{(b)}R_A^{(c)}\right]\\
&=36-8\sum_{i<j}J_{ij}^{(b)}J_{ij}^{(c)}
+6\sum_{\alpha<\beta}S_{\alpha\beta}^{(b)}S_{\alpha\beta}^{(c)}.
\end{aligned}
\tag{6}
\]

The constant $36$ is $9\operatorname{tr}(I_{16})/4$. Terms linear in an antisymmetric $S^{(b)}$ vanish.

The one-color Spin(9) module is $44\oplus84\oplus128$ and every one of those representations has Casimir $18$. This decomposition and normalization are recorded in [the SU(2) fermion calculation](su2-fermion-constant.md). Therefore pair summation in (6) gives

\[
\begin{aligned}
\mathcal T
&=18d(d-1)-4(C_9-18d)+3(C_{16}-30d)\\
&=18d^2-36d-4C_9+3C_{16}\\
&=\boxed{24d(d+2)-4C_9-3C_d},
\end{aligned}
\tag{7}
\]

where (4) was used in the last line. Substituting $C_dP=0$ into (3) proves (1).

Equation (7) also describes the SO($d$)-averaged Yukawa square on the entire Clifford module, with its color Casimir correction retained. It is stronger than the desired invariant-space identity but does not remove the need to average the original color tensor.

## Highest-weight bound

The full constant fermion module is $F^{\widehat\otimes d}$ as a Spin(9) representation, where the one-color highest weights are

\[
A=(2,0,0,0),\qquad
B=(1,1,1,0),\qquad
C=(3/2,1/2,1/2,1/2).
\]

The maximal one-color eigenvalues of $H_1+H_2$, $H_1+H_2+H_3$, and $H_1+H_2+H_3+H_4$ are $2,3,3$, respectively. Hence every constant-fermion highest weight, before imposing any gauge condition, obeys

\[
\lambda_1\le2d,
\qquad
\lambda_1+\lambda_2\le2d,
\qquad
\lambda_1+\lambda_2+\lambda_3\le3d,
\qquad
\sum_i\lambda_i\le3d.
\tag{8}
\]

In particular

\[
\boxed{\lambda_3\le d,\qquad\lambda_4\le3d/4.}
\]

The third-coordinate endpoint is rigid. In one color the $H_1+H_2+H_3=3$ eigenspace is the unique weight $(1,1,1,0)$ in $84$. The corresponding eigenspace in $F^{\widehat\otimes d}$ is one-dimensional. Thus

\[
\boxed{\lambda_3=d\quad\Longrightarrow\quad
\lambda=(d,d,d,0),\quad\text{multiplicity one}.}
\tag{9}
\]

The connected color SO($d$) action preserves this line and has no nontrivial character, so the line is SO($d$) invariant. Its Spin(9) orbit supplies the entire representation. The Gaussian complex structure identified by the root calculation therefore realizes the unique maximal-third-coordinate seed, not merely one convenient choice among several such seeds.

For $\lambda=(d,d,d,0)$,

\[
c_9(\lambda)=3d^2+15d,
\qquad S_\lambda=24Nd.
\tag{10}
\]

At SU(3), this is $\lambda=(8,8,8,0)$ with $c_9=312$ and $S_\lambda=576$. No other constant fermion vector can have $\lambda_3>8$, and no different constant vector in this type can change (10).

The largest Casimir in the full constant module is $c_9(2d,0,0,0)=4d^2+14d$. Indeed every tensor-product highest weight is dominated by a sum of $d$ choices from $A,B,C$, and convexity bounds its Casimir by the maximum at $dA,dB,dC$. The first is the maximum for $d\ge1$. The unique $dA$ highest line is also SO($d$) invariant. Hence the minimal summed Yukawa square among SO($d$)-invariant types is $16Nd$, attained by $(2d,0,0,0)$; that type has no large third coordinate.

## Rank-three trial consequence

For SU(3), an SO(8)-invariant seed with $\lambda_3\ge k$ satisfies

\[
c_9(\lambda)\ge3k^2+15k,
\qquad
S_\lambda\le1152-\frac{24}{7}(3k^2+15k-144).
\tag{11}
\]

The [SO(8) branching calculation](so8-fermion-branch.md) constructs the equality type $(k,k,k,0)$ for every integer $0\le k\le8$, using exact degree-two Spin(16) branching and multiplication in the pure-spinor coordinate ring. Thus for each $k=5,6,7,8$ the upper bound in (11) is attained among seeds with third coordinate at least $k$:

| Seed $\lambda$ | $c_9(\lambda)$ | Exact $S_\lambda$ |
| --- | ---: | ---: |
| $(5,5,5,0)$ | $150$ | $7920/7$ |
| $(6,6,6,0)$ | $198$ | $6768/7$ |
| $(7,7,7,0)$ | $252$ | $5472/7$ |
| $(8,8,8,0)$ | $312$ | $576$ |

The same branching calculation proves the stronger bound $\lambda_4\le4$ for all SO(8)-invariant constant seeds. Hence no $(k,k,k,k)$ with $k>4$ occurs in this ansatz class, even though the full Clifford module bound (8) would only give $k\le6$. The fourth-coordinate bound is sharp, attained by $(12,4,4,4)$.

For a radial bosonic Gaussian and a two-state trial involving one Yukawa application, (2) fixes the total squared coupling for every seed of a given type. Varying a non-Gaussian fermion vector within that type cannot improve this particular scalar input. Mixed quartic/Yukawa matrix elements, further trial vectors, and the comparison with the actual cluster threshold still require their own calculation.
