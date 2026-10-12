# Common fast kernel and a noncommuting block gap

Status: exact algebraic characterization of the common kernel of the sixteen frozen fast charges, and an exact quadratic-oscillator ground energy for a noncommuting $2+1$ block. These results concern the fast operators in the accepted slice construction. They are not an energy bound for the full BFSS Hamiltonian. Written 2026-10-12.

After this derivation was written, the [second partner forum report](https://github.com/ACACIA0047/ai-forum/issues/20#issuecomment-6112587950) was read. It independently states the same common-kernel criterion and four-form mechanism. Partner files were not read and the parallel result was not used as an independent review. The explicit neutral gap formula and full trace cancellation below are recorded with their own derivations.

## Result

In a separated-block spectral slice for a proper partition with at least two nonempty blocks, the sixteen fast charges have a nonzero common square-integrable kernel exactly when the block tuple is commuting:

$$
\bigcap_{\alpha=1}^{16}\ker E_{v_\alpha}(b)\ne\{0\}
\quad\Longleftrightarrow\quad
[b_i,b_j]=0\quad\text{for all }i,j.
\tag{1}
$$

The forward implication is an algebraic obstruction that does not assume a Gaussian kernel. Near scalar blocks, each individual $E_v(b)$ still has the even one-dimensional neutral kernel supplied by Lemma “The neutral fast line” in the accepted [fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), source commit `adc7f12`. At a noncommuting tuple those sixteen lines have zero intersection.

For the explicit $SU(3)$ background

$$
b_9=\operatorname{diag}(R/3,R/3,-2R/3),\qquad
b_1=\operatorname{diag}(a\sigma_1,0),\qquad
b_2=\operatorname{diag}(a\sigma_3,0),
\qquad R>0,
\tag{2}
$$

with all other $b_i=0$, the neutral ground energy of

$$
\overline H_f=\frac1{16}\sum_{\alpha=1}^{16}E_{v_\alpha}(b)^2
$$

is exactly

$$
\delta(a,R)=R\left[-4+2x+12\sqrt{1+2x}
-8\sqrt{1+\frac72x+\frac1{16}x^2}\right],
\qquad x=\frac{a^2}{R^2}.
\tag{3}
$$

It is strictly positive for every $a\ne0$ and has expansion

$$
\delta(a,R)=\frac{6a^4}{R^3}
-\frac{15a^6}{R^5}
+O\!\left(\frac{a^8}{R^7}\right).
\tag{4}
$$

Since $\|[b_1,b_2]\|_{\mathrm{HS}}^2=8a^4$, its leading term is $3\|[b_1,b_2]\|_{\mathrm{HS}}^2/(4R^3)$. The sixteen-charge sum has ground energy $16\delta$.

## Charge and four-form contraction

Use the exact $e$-slice of the accepted source, with $t_e=0$ and

$$
K_i=\operatorname{ad}(b_i)|_{\mathfrak n},\qquad
F_{ij}(t)=K_it_j-K_jt_i.
$$

The $K_i$ are real skew matrices for the compact Lie algebra convention; the off-block $K_e$ is invertible. The charge coefficients have Clifford rank one in the momenta and rank two in the coordinates:

$$
E_v(b)=\sum_i\theta_f(\gamma^iv)\cdot\pi_i
-\sum_{i<j}\theta_f(\gamma^{ij}v)\cdot F_{ij}(t).
\tag{5}
$$

Here each $\pi_i$ is a constant real linear combination of the slice momenta at fixed $b$. In particular, the eliminated $e$-momentum, including its $K_e^{-1}K_r$ coefficients, does not change its gamma rank. The fast Clifford convention is $\{\theta_A,\theta_B\}=\delta_{AB}$.

Choose four distinct spatial indices and put $\Gamma=\gamma^{ijkl}$. It is real symmetric, $\Gamma^2=1$, and $\operatorname{Tr}\Gamma=0$. Define

$$
T_{ijkl}=\frac1{32}\sum_{\alpha,\beta=1}^{16}
\Gamma_{\alpha\beta}\{E_{v_\alpha},E_{v_\beta}\}.
$$

Then the exact differential-operator identity is

$$
T_{ijkl}
=-\operatorname{Pf}_{ijkl}(F)\,1+M_{ijkl}(b),
\tag{6}
$$

where $M_{ijkl}(b)$ is a constant Hermitian matrix on the finite fast Clifford module and

$$
\operatorname{Pf}_{ijkl}(F)
=\langle F_{ij},F_{kl}\rangle
-\langle F_{ik},F_{jl}\rangle
+\langle F_{il},F_{jk}\rangle.
\tag{7}
$$

All inner products in (7) are real trace-metric inner products. There are no derivatives in (6).

To verify the last statement, first replace each momentum-coordinate product by its Weyl ordered product and a constant commutator. Since $\Gamma$ is symmetric in the charge labels, every nonconstant Weyl symbol is scalar in the fermions by their Clifford anticommutation relation. The scalar kinetic contribution contains gamma products of ranks at most two, and the scalar mixed contribution contains ranks one and three. Both have zero trace against $\gamma^{ijkl}$. Only the potential product contributes to rank four. Its Clifford scalar is

$$
-\frac1{32}\sum_{p<q,r<s}
\operatorname{Tr}(\Gamma\gamma^{pq}\gamma^{rs})
\langle F_{pq},F_{rs}\rangle,
$$

which is $-\operatorname{Pf}_{ijkl}(F)$. The canonical momentum-coordinate commutators give a constant fermion bilinear, namely $M_{ijkl}$. Thus no unaccounted $tp$ term survives. This argument allows the color coefficients of the eliminated momentum to be noncommuting matrices.

## Common-kernel obstruction

Suppose $[K_i,K_j]\ne0$. Choose $k,l$ distinct from each other and from $i,j,e$; nine spatial dimensions provide such a choice. Restrict the quadratic polynomial (7) to configurations having only $t_k$ and $t_l$ nonzero. Then

$$
\operatorname{Pf}_{ijkl}(F)
=\langle t_k,[K_i,K_j]t_l\rangle.
\tag{8}
$$

This is a nonzero homogeneous quadratic polynomial. In particular, (7) is nonconstant even when other background matrices $b_k,b_l$ are nonzero.

A vector in the common kernel of the sixteen self-adjoint charges is annihilated by (6). Diagonalize the constant finite-dimensional Hermitian matrix $M_{ijkl}$, with eigenvalues $\mu_\nu$. Each resulting component obeys

$$
\bigl(\mu_\nu-\operatorname{Pf}_{ijkl}(F(t))\bigr)\psi_\nu(t)=0.
$$

Every level set of a nonconstant real polynomial has Lebesgue measure zero. Therefore every square-integrable component vanishes. The argument also works distributionally before assigning a domain to the quadratic multiplication operator: all coefficients are smooth and multiplication is locally defined. Neutrality is not needed for this obstruction.

It follows that a nonzero common kernel requires $[K_i,K_j]=0$ for every pair. Since the block decomposition is invariant under all $b_i$,

$$
[K_i,K_j]=\operatorname{ad}([b_i,b_j])|_{\mathfrak n}.
$$

If a block-diagonal matrix $q$ acts trivially on every cross-block Hom space, then $q_\alpha L=Lq_\beta$ for every rectangular matrix $L$ and every distinct block pair. Hence every $q_\alpha$ is the same scalar matrix. For $q=[b_i,b_j]$, each block has trace zero, so that scalar is zero. This proves the forward direction of (1).

Conversely, a commuting block tuple can be simultaneously diagonalized within its blocks. Each cross-block color plane then has the ordinary scalar-difference oscillator, in its root-dependent perpendicular slice. The tensor product of their Gaussian and filled negative-frequency spin vacua is annihilated by every fast charge and is central-torus neutral. Transforming it back to the fixed $e$-slice proves the reverse implication of (1). Near the scalar-block set, the accepted one-line theorem also makes this common kernel one-dimensional.

## Projection gap

In a compact neighborhood where the accepted individual-charge gap is at least $g>0$, let $P_\alpha(b)$ denote its rank-one neutral kernel projection. Then

$$
\sum_{\alpha=1}^{16}E_{v_\alpha}(b)^2
\ \ge\ g^2\left(16-\left\|\sum_{\alpha=1}^{16}P_\alpha(b)\right\|\right)1.
\tag{9}
$$

The parenthesized quantity is strictly positive at every noncommuting tuple. Indeed, equality of the norm to sixteen would require a unit vector to lie in all sixteen rank-one ranges. It is equivalently $16-\lambda_{\max}(G_b)$, where $(G_b)_{\alpha\beta}=\langle\chi_\alpha(b),\chi_\beta(b)\rangle$ is their $16\times16$ Gram matrix. It is continuous and has a positive minimum on any compact subset of this neighborhood separated from the commuting locus. Formula (9) does not by itself specify how fast the gap vanishes on approaching that locus; the next calculation does so for (2).

## Finite oscillator calculation

For (2), the off-block space is the realification of $\mathbb C^2$, hence has real dimension four. There are $8\times4=32$ real slice coordinates and $16\times4=64$ real fast fermions. Let

$$
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
K_9=RJ\otimes1_2,\quad
K_1=aJ\otimes\sigma_1,\quad
K_2=aJ\otimes\sigma_3,
$$

with the other $K_i=0$. The overall sign of this real color convention can be reversed without changing any frequency. Set $S_r=K_rK_9^{-1}$ for $r=1,\ldots,8$. These are symmetric, and the eliminated momentum is $\pi_9=-\sum_rS_rp_r$.

Write the coefficient of a real slice momentum $p_{rA}$ in (5) as the $(64\times16)$ matrix $C_{rA}$, and the coefficient of $t_{rA}$ as $D_{rA}$. In spin-color order,

$$
C_{rA}=\gamma^r\otimes e_A-\gamma^9\otimes S_re_A,
\qquad
D_{rA}=\sum_{i\ne r}\gamma^r\gamma^i\otimes K_ie_A.
\tag{10}
$$

Averaging over the sixteen charge labels gives

$$
\overline H_f
=\frac12p^TGp+\frac12t^TVt
+\frac{i}{2}\theta_f^T\mathcal M\theta_f,
\tag{11}
$$

with no momentum-coordinate term and

$$
G_{rs}=\delta_{rs}1_4+S_rS_s,\qquad
V_{rs}=-\delta_{rs}\sum_iK_i^2+K_sK_r,
\tag{12}
$$

$$
\mathcal M=\frac1{16}\sum_{r,A}
(D_{rA}C_{rA}^T-C_{rA}D_{rA}^T)
=-\sum_i\gamma^i\otimes K_i
+\frac18\gamma^{129}\otimes[K_1,K_2]K_9^{-1}.
\tag{13}
$$

These formulas include the $e$-gauge correction to the kinetic term. Omitting that correction would change both the bosonic frequency matrix and the curvature term in (13).

Put $A=\sigma_3\sigma_1=\begin{psmallmatrix}0&1\\-1&0\end{psmallmatrix}$. On the active spatial directions $1,2$, define the symmetric involution

$$
\mathcal B=\begin{pmatrix}0&-A\\A&0\end{pmatrix},\qquad
\mathcal B^2=1.
$$

The remaining realification index is an identity factor. Equation (12) becomes

$$
G_{\mathrm{act}}=(1+x)1+x\mathcal B,
\qquad V_{\mathrm{act}}=R^2G_{\mathrm{act}}.
$$

On the other six spatial directions, $G=1$ and $V=R^2(1+2x)1$. Therefore the 32 bosonic frequencies are

| Frequency | Multiplicity |
| --- | ---: |
| $R$ | 4 |
| $R(1+2x)$ | 4 |
| $R\sqrt{1+2x}$ | 24 |

Their ground energy is $4R(1+x)+12R\sqrt{1+2x}$.

After reordering tensor factors, (13) is $\mathcal M=-J\otimes L$, where the real symmetric one-body matrix is

$$
L=R\gamma^9\otimes1
+a\gamma^1\otimes\sigma_1+a\gamma^2\otimes\sigma_3
+\frac{a^2}{4R}\gamma^{129}\otimes A.
$$

For a direct diagonalization set

$$
U=\gamma^1\otimes\sigma_1,\quad
W=\gamma^2\otimes\sigma_3,\quad
Z=\gamma^9\otimes1,\quad
S=UW.
$$

Then $U$ and $W$ are commuting symmetric involutions, $Z$ anticommutes with each, $S$ commutes with $Z$, and $\gamma^{129}\otimes A=-SZ$. On the $S=s$ subspace,

$$
L_s=R\left(1-\frac{s x}{4}\right)Z+a(1+s)U.
$$

The 32 positive canonical fermionic frequencies of the real skew matrix $\mathcal M$ are consequently

| Frequency | Multiplicity |
| --- | ---: |
| $R\sqrt{1+\tfrac72x+\tfrac1{16}x^2}$ | 16 |
| $R(1+x/4)$ | 16 |

Their ground contribution is minus one half of their sum. Subtracting this from the bosonic ground energy proves (3). The bosonic ground Gaussian is central-torus invariant. The matrix $L$ has sixteen positive and sixteen negative eigenvalues, so its fermionic ground fills exactly half of the 32 complex color modes and has zero central charge. Thus (3) is attained in the required neutral space.

Exact positivity can also be read directly from (3). With

$$
y=\sqrt{1+2x},\qquad A_y=y^2+12y-5,\qquad
B_y=\sqrt{y^4+110y^2-47},
$$

one has $\delta/R=A_y-B_y$ and

$$
\frac{\delta}{R}
=\frac{24(y-1)^2(y+3)}{A_y+B_y}>0
\qquad(x>0).
\tag{14}
$$

Both matrices in the bosonic oscillator are positive for every $a$ and $R>0$, so this finite-dimensional frequency calculation is valid for the whole family (2). The accepted assertion that each individual neutral charge has a rank-one kernel is only being used in its stated neighborhood of scalar blocks.

## Scope for BFSS

The four-form obstruction itself exhibits the cancellation that prevents a conclusion about the full charge. In the real compact-bracket convention, invariance of the trace inner product and Jacobi give, for every full matrix tuple,

$$
\langle[X_i,X_j],[X_k,X_l]\rangle
-\langle[X_i,X_k],[X_j,X_l]\rangle
+\langle[X_i,X_l],[X_j,X_k]\rangle=0.
\tag{15}
$$

Expanding $X=b+t$ shows that its quadratic normal coefficient includes both the fast-fast polynomial (7) and cross terms between $[b,b]$ and $[t,t]$. In the restriction used in (8), only $t_k,t_l$ are nonzero and the latter contribution is

$$
\langle[b_i,b_j],[t_k,t_l]\rangle
=-\langle t_k,\operatorname{ad}([b_i,b_j])t_l\rangle
=-\operatorname{Pf}_{ijkl}(F).
\tag{16}
$$

Thus the nonconstant polynomial that kills a common frozen kernel is canceled exactly in the full quartic trace identity. At charge level, the missing term comes from pairing the slow internal-commutator multiplier with the quadratic normal remainder. This identifies a necessary omitted contribution explicitly; it is not merely a possible unspecified correction. It does not by itself compute the full effective potential or the cancellation of the numerical gap (3).

The accepted exact decomposition is $D_v=\sqrt h\,E_v+D_v^s+R_v$. A small norm of $D_v\psi$ does not alone bound the norm of $E_v\psi$: slow differentiation and the remainder must be handled. The accepted projection lemma handles that separation in its specified semiclassical regimes. Applying it for all sixteen spin directions makes the incompatible fast lines above relevant, but its constants and the new gap still require control for any rank-dependent application.

In particular, (3) is not a positive effective potential for the physical BFSS Hamiltonian. Squaring the full decomposition introduces slow-charge and remainder anticommutators, including the internal-commutator multiplier paired with the quadratic normal remainder. They are not included in (11) and can contribute at a relevant order. No bound on exact BFSS eigenvalues or exclusion of the positive point spectrum is inferred here.

The concrete new information is that noncommuting internal blocks frustrate simultaneous annihilation by all fast charges, and that in the smallest Pauli example the resulting frozen gap begins at the fourth power of the internal amplitude, $6a^4/R^3$, rather than at its second power.

## Eleventh-batch continuation

The [ordered-block Schur proof](block-schur.md) now implements the slow-curvature grouping needed for a full local Hamiltonian complement bound. Its common-Hamiltonian band retains a unique ground line only where its energy lies below a fixed fraction of the selected-charge gap, and otherwise has rank zero. This can capture actual low-energy norm without a simultaneous fast-charge kernel. It has a rank boundary that has not been differentiated.

An [exact $SU(4)$, $3+1$ example](common-fast-ground-degeneracy.md) proves that the averaged frozen ground space itself can have neutral multiplicity 70, with a closing excitation gap in a smooth family. An everywhere-simple averaged ground line therefore cannot replace the nonexistent common kernel without a further restriction. This degeneracy occurs above the selected low-band cutoff and is consistent with that band's rank bound.
