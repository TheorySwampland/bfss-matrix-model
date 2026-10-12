# Transfer forced by the boundary Clifford algebra

Status: a quantitative alternative for the actual physical Dirichlet spectrum, and an explicit obstruction to a regular boundary realization preserving the full sixteen-charge algebra. The result does not settle the local low count or Physics Atlas #70. Written 2026-10-12, ninth batch. The derivation has not received a separate independent review.

The tenth-batch [radius-persistence theorem](core-radius-flow.md) controls the intermediate transfer under a persistent spectral-gap hypothesis by a nested-domain collar argument. It works already at natural radii and yields a gap-free 256-level count from one positive persistent level. A [global charge propagation construction](core-propagation-count.md) gives the same total-count conclusion by a different mechanism. Neither establishes the persistence premise or the lower local count needed for core exclusion.

## Result

The complete charge algebra gives more than a perturbative approximate-multiplet test. The [finite-compression theorem](core-clifford-compression.md) says that every finite $H_D$-invariant subspace whose dimension is not divisible by 256 loses an entire normalized superpartner in some real charge direction. Combining this with the actual common-radius pressure estimate gives a quantitative alternative:

$$
\boxed{\text{massive packet dimension divisible by 256}
\quad\text{or}\quad
\text{almost unit transfer to intermediate Dirichlet levels}.}
\tag{1}
$$

The transfer is an actual lower bound, not merely a failure of an upper estimate. Under the endpoint hypotheses below, the contribution from a finite lower cluster is $O(N^{-2/3})$, and the ultraviolet contribution above $N^{1/3+\delta}$ is $O(N^{-\delta}+N^{-2\delta})$. The remaining transfer is therefore at least one minus these errors. The result is uniform in all real charge directions and uses a single selected radius.

A second theorem excludes one proposed way of removing that transfer. At every rank $N\geq2$ and radius $R>0$, the physical ball has a regular boundary point and a horizontal tangential covector at which any common self-adjoint boundary symbol for the sixteen charges intersects a charge's decaying Cauchy-data symbol in dimension $\dim\mathcal F_N/4$. Consequently a common regular elliptic boundary realization of the full real sixteen-charge family is impossible. This includes a common smooth local projector and a common classical order-zero pseudodifferential projector on a regular physical boundary chart. It does not exclude charge-dependent boundary conditions, singular conditions outside this class, or an abstract nonlocal operator unrelated to the BFSS differential charges.

## Exact compression

Let $H_D$ be the canonical physical Dirichlet Hamiltonian on $B_R$, and let $P$ be a nonzero finite orthogonal projection commuting with $H_D$. Its range is in the Dirichlet operator domain. For a real unit spinor $v$, define

$$
Q_v=\sum_{\alpha=1}^{16}v_\alpha Q_\alpha,\qquad
V_v=Q_vH_D^{-1/2},\qquad
T_v=PQ_vP,\qquad L_v=(I-P)Q_vP.
\tag{2}
$$

The charge in $V_v$ is the minimal ball charge. The equality of its form norm with the Dirichlet form makes $V_v$ an isometry. Symmetry of $Q_v$ on $H^1_0$ makes $T_v$ Hermitian, and the exact form identity gives

$$
T_v^2=H_D|_{\operatorname{ran}P}-L_v^*L_v.
\tag{3}
$$

The relevant finite-dimensional theorem and its primary source are recorded in [core-clifford-compression.md](core-clifford-compression.md). Applied to the real Hermitian pencil $v\mapsto T_v$, it implies

$$
256\nmid\operatorname{rank}P
\quad\Longrightarrow\quad
\exists\,v\in S^{15},\ w\in\operatorname{ran}P,\ \|w\|=1:
\quad PV_vw=0,\quad\|(I-P)V_vw\|=1.
\tag{4}
$$

Indeed, the pencil must have a singular member. For a nonzero $u\in\ker T_v$, take $w=H_D^{1/2}u/\|H_D^{1/2}u\|$. No spectral-width assumption and no approximate Clifford perturbation estimate is needed. Conversely, a strict operator bound $\sup_v\|(I-P)V_vP\|<1$ forces divisibility by 256.

This is a local statement. The $w$ in (4) may be a linear combination of Dirichlet eigenvectors of different energies. It is not asserted to be a global BFSS eigenvector or a Dirichlet eigenvector.

## Lower-cluster leakage

Write $u_j$ for an orthonormal physical Dirichlet eigenbasis and $\lambda_j$ for its ordered eigenvalues. Put $p_j=\|\partial_\nu u_j\|^2_{L^2(\partial B_R)}$. The exact boundary matrix formula from [core-count.md, equation (20)](core-count.md) gives

$$
\langle u_k,Q_vu_j\rangle
=\frac{i}{2(\lambda_k-\lambda_j)}
\int_{\partial B_R}(\partial_\nu u_k)^*
c_v(\nu)\partial_\nu u_j\,dS
\quad(\lambda_k\ne\lambda_j).
\tag{5}
$$

Since $\|c_v(\nu)\|=1/\sqrt2$ for every real unit $v$,

$$
|\langle u_k,Q_vu_j\rangle|^2
\leq\frac{p_kp_j}{8(\lambda_k-\lambda_j)^2}.
\tag{6}
$$

Suppose the first $J$ chosen eigenvectors split into a lower cluster $Z$ of dimension $K$ and a packet $P$ of dimension $J-K$, with

$$
\lambda_k\leq E_0\quad(k\leq K),\qquad
E_-\leq\lambda_j\leq E_+\quad(K<j\leq J),\qquad
g=E_--E_0>0.
\tag{7}
$$

Then the actual normalized transfer to the lower cluster has the bound

$$
\boxed{
\|ZV_vP\|^2
\leq\|ZV_vP\|_{\mathrm{HS}}^2
\leq
\frac{\left(\sum_{k\leq K}p_k\right)
      \left(\sum_{K<j\leq J}p_j\right)}
     {8E_-g^2}.
}
\tag{8}
$$

This is uniform over the full sphere of real charge directions, not only the sixteen basis charges. It uses finitely many genuine normal derivatives and has no ultraviolet sum. For $K=0$, this leakage is identically zero.

## Shared-radius alternative

Choose $0<R_0<R_1$ and fixed integers $0\leq K<J$. Assume

$$
\lambda_J(R_0)\leq E_+,\qquad
\lambda_{K+1}(R_1)\geq E_->0,
\tag{9}
$$

and, when $K>0$,

$$
\lambda_K(R_0)\leq E_0<E_-.
\tag{10}
$$

Domain monotonicity makes the split (7) valid throughout the radius interval. Thus the pressure-selected radius from [core-count.md, equation (24)](core-count.md) can be used without separately choosing a radius for each charge or cluster:

$$
S_R:=\sum_{j=1}^Jp_j(R)
\leq\frac{2J\lambda_J(R_0)}{R_1-R_0}.
\tag{11}
$$

At this radius, (8) and the elementary product bound $S_ZS_P\leq S_R^2/4$ give

$$
\|ZV_vP\|^2\leq
\eta_R:=
\frac{J^2\lambda_J(R_0)^2}
     {8E_-g^2(R_1-R_0)^2}.
\tag{12}
$$

Set $\eta_R=0$ when $K=0$, without introducing $E_0$ or $g$.

For $\Lambda>E_+$, let $\mathcal T_N(\Lambda,E_+;R)$ be the explicit resolvent trace bound in [core-count.md, equation (25)](core-count.md). Its proof and the common-radius pressure estimate apply unchanged to every $Q_v$, because the only charge-specific boundary coefficient used there is $c_v(\nu)^2=I/2$. They give

$$
\|\mathbf1_{[\Lambda,\infty)}(H_D)V_vP\|^2
\leq
\kappa_R:=
\frac{J\lambda_J(R_0)}
     {4E_-(R_1-R_0)}
\mathcal T_N(\Lambda,E_+;R).
\tag{13}
$$

Let $P_J=Z+P$ be the projection onto those first $J$ eigenvectors and define the remaining intermediate projection

$$
M_\Lambda=\mathbf1_{[0,\Lambda)}(H_D)-P_J.
\tag{14}
$$

It is an orthogonal projection, including any additional vectors at a degenerate endpoint. Its spectral energies are at least $\lambda_J(R)$ and less than $\Lambda$; no artificial positive gap above the first $J$ levels is assumed.

If $256\nmid(J-K)$, choose $v,w$ from (4) for the packet $P$. The components in $Z$, $M_\Lambda$, and $\mathbf1_{[\Lambda,\infty)}$ are mutually orthogonal and exhaust $V_vw$, since its component in $P$ vanishes. Therefore

$$
\boxed{
\exists\,v\in S^{15},\ w\in\operatorname{ran}P,\ \|w\|=1:
\qquad
\|M_\Lambda V_vw\|^2\geq1-\eta_R-\kappa_R.
}
\tag{15}
$$

All quantities in (15) concern the actual physical Dirichlet operator. The lower bound can be vacuous at small rank, but its error is explicit.

For the natural radius, take $R_i=C_is_N$ with $0<C_0<C_1$, and $E_-=a/(2N)$, $E_+=b/(2N)$. When $K>0$, take $E_0=a_0/(2N)$ with fixed $0\leq a_0<a\leq b$. Under (9)–(10), the shared radius then obeys, for each fixed $0<\delta\leq2$,

$$
\boxed{
256\nmid(J-K)
\ \Longrightarrow\
\exists\,v,w:
\quad
\left\|
\left(\mathbf1_{[0,N^{1/3+\delta})}(H_D)-P_J\right)V_vw
\right\|^2
\geq1-C\left(N^{-2/3}+N^{-\delta}+N^{-2\delta}\right).
}
\tag{16}
$$

Here $J,K,C_0,C_1,a,a_0,b,\delta$ are fixed, and the $N^{-2/3}$ term is omitted for $K=0$. The estimate for $\eta_R$ follows from $Ns_N^{-2}=O(N^{-2/3})$; that for $\kappa_R$ is the established ultraviolet estimate.

For a single lower direction, this gives a precise version of the proposed “one or a positive multiplet” alternative: either $J-1$ is divisible by 256, or a normalized charge direction transfers almost entirely out of the remaining $J-1$ states into the intermediate spectrum. The boundary calculation has therefore located an obligatory order-one term. Eliminating it would prove the desired multiplicity statement; neither small pressure nor the full charge algebra makes it vanish.

## Common boundary condition

The alternative of changing the boundary to preserve the full charge algebra meets an explicit principal-symbol obstruction. We state its class precisely. Work near a regular gauge orbit on the ball boundary, so physical spinors are sections of a finite-rank bundle on a smooth local quotient. Consider one common boundary trace condition given by a smooth local projector, or more generally a classical order-zero pseudodifferential projector. Suppose its resulting charge realizations are self-adjoint and regular elliptic for every real $Q_v$.

This includes a regular realization preserving the full BFSS supersymmetry algebra with one Hamiltonian: self-adjoint charges with that common square have the same domain $D(H^{1/2})$, and the common form norm supplies the same regular estimate for each real charge direction. The theorem does not require Spin(9) invariance of the proposed boundary projector.

At a boundary point and a nonzero tangential covector, let $L$ be the allowed principal-symbol subspace. Green's formula and self-adjointness require

$$
\dim L=\frac12\dim\mathcal F_N,\qquad
\langle \ell,c_\alpha(\nu)\ell'\rangle=0
\quad(\ell,\ell'\in L,\ \alpha=1,\ldots,16).
\tag{17}
$$

For a pseudodifferential projector these are the principal conditions at the same covector. The elliptic complementing condition requires $L$ to be transverse to the decaying normal-symbol subspace. These are the standard boundary-symbol conditions; see [Booß-Bavnbek, Lesch and Zhu, arXiv:0803.4160v3](https://arxiv.org/html/0803.4160v3), §2.3 and §5.3. The construction below takes place at a regular physical point and a horizontal covector, so it is not an obstruction arising only in discarded gauge directions.

Choose traceless Hermitian $A,B$ whose common centralizer is the center of $SU(N)$, normalized by $2(\|A\|^2+\|B\|^2)=1$. Define the unit outward normal and unit tangential covector

$$
\nu=(A,B,A,-B,0,\ldots,0),\qquad
\eta=(-B,A,B,A,0,\ldots,0).
\tag{18}
$$

The actual boundary point is $X=R\nu$. Its orbit is regular at every rank $N\geq2$. Directly,

$$
\langle\nu,\eta\rangle=0,\qquad
|\nu|=|\eta|=1,\qquad
\sum_I[\nu_I,\eta_I]=0.
\tag{19}
$$

The last identity proves that $\eta$ is horizontal for the gauge action. It is nonzero in the physical boundary cotangent space. For example, the two identical $A$ entries receive opposite $\eta$ variations, which cannot be a common infinitesimal conjugation.

Choose a real unit spinor $v$ in the $-1$ eigenspace of $\Gamma^{1234}$. This eigenspace has dimension eight. Put

$$
w=\Gamma^{12}v=\Gamma^{34}v.
\tag{20}
$$

Then $v,w$ are orthogonal real unit spinors, and the actual BFSS symbols satisfy

$$
\boxed{c_v(\eta)=c_w(\nu).}
\tag{21}
$$

For example, $\Gamma^1w=\Gamma^2v$, $\Gamma^2w=-\Gamma^1v$, $\Gamma^3w=\Gamma^4v$, and $\Gamma^4w=-\Gamma^3v$; insertion into (18) proves (21), with no approximation to the matrix tuple.

Normalize the normal generators by $G_z=\sqrt2\,c_z(\nu)$ for real spinors $z$. They give the exact Clifford relations $\{G_z,G_{z'}\}=2\langle z,z'\rangle I$. Condition (17) and the half-dimensionality of $L$ imply

$$
G_zL=L^\perp,\qquad G_zL^\perp=L
\quad(|z|=1).
\tag{22}
$$

Hence every even normal Clifford product preserves $L$. Up to the harmless choice of inward or outward normal, the tangential normal-form symbol of $Q_v$ at $\eta$ is

$$
b_v=\pm2i\,c_v(\nu)c_v(\eta)=\pm iG_vG_w,
\qquad b_v^*=b_v,\qquad b_v^2=I.
\tag{23}
$$

It preserves $L$. Choose a real unit spinor $z$ orthogonal to $v,w$. The unitary even product $U=G_vG_z$ preserves $L$ and anticommutes with $b_v$. Therefore $U$ exchanges the $+1$ and $-1$ eigenspaces of $b_v$ inside $L$, proving

$$
\boxed{
\dim\bigl(L\cap\ker(b_v-I)\bigr)
=\dim\bigl(L\cap\ker(b_v+I)\bigr)
=\frac14\dim\mathcal F_N.
}
\tag{24}
$$

One of these is the decaying normal-symbol subspace. Its intersection with $L$ is nonzero, so the elliptic complementing condition fails. This proves the asserted obstruction for the full real charge family at every $R,N$, including $R\asymp s_N$. The quartic and Yukawa coefficients affect lower orders and cannot remove this principal-symbol intersection.

## Direction

Equation (16) sharpens the missing information: a nonmultiplet massive packet must send essentially a whole normalized superpartner into the intermediate Dirichlet spectrum, once the finite lower cluster and ultraviolet tail are controlled. The unresolved task is to estimate that actual transfer, or to show it forces additional levels inside a sufficiently narrow mass window. It cannot be replaced by asserting that small boundary pressure already preserves the packet.

Equation (24) also removes the straightforward full-supersymmetry boundary replacement from consideration within the regular elliptic class. A boundary method may preserve a smaller charge algebra, use charge-dependent domains, or explicitly retain the boundary transfer. Such a method would still need an ordinary spectral-count comparison. Neither theorem decides whether the required 256th local level lies above the mass window, and neither constructs a positive global spectral atom.
