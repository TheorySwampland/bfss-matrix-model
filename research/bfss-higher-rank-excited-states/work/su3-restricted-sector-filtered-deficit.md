# SU(3) restricted-sector filtered deficit

Date: 2026-10-23. Batch: 090. Status: an actual lower bound for the unchanged complete filtered observation when its radiation projection is confined to the previously constructed contact sector. The deficit is at least $1/64$, independently of basis enumeration. This proves insufficiency of that sector-restricted radiation proof. It does not rule out the complete filtered test with a future radiation map covering additional sectors.

The unit [ENTRY](../ENTRY.md) was read fully. The observation and filter are exactly those of [filtered radiation deficit](su3-filtered-radiation-deficit.md). The actual regular charge lift is used through [high-energy return scale](su3-high-energy-return-scale.md), equations (5)–(10), without recalculating its coefficients. The ordinary contact type and its dimension are the accepted ones in [fixed-type crossing packet](fixed-type-crossing-packet.md). No numerical computation or earlier check is repeated.

## Unchanged complete observation

Use the full physical $H=H_3$, with all ordinary types and the complete Clifford module. Keep

$$
R=2^{6019},\qquad S=R+2^{14},\qquad
P=e_{B_S}\mathbf1_{[0,4]}(H_{B_S}^{\rm phys})r_{B_S},
$$
$$
F(\lambda)=\lambda e^{-(\lambda-3/4)^2},\qquad
\mathcal T_P(P_{\rm rad})
=\|(1-P_{\rm rad})F(H)P\|_{\rm HS}^2.
\tag{1}
$$

Thus $P$ is the complete physical Dirichlet observation, not its compression to the old contact type. The accepted sufficient exclusion threshold is $\mathcal T_P<2^{-18030}$ for the band $[1/2,1]$.

Let $\Pi_\Lambda$ be the full physical isotypic projector for

$$
\Lambda=(6,6,6,0),\qquad d_\Lambda=4\,744\,224.
\tag{2}
$$

The result below assumes only that the available radiation projection obeys $P_{\rm rad}\le\Pi_\Lambda$. This includes the original equivariant contact-sector radiation construction and any enlargement still confined to that ordinary type. It does not assume the complete absolutely continuous projection has this property. Both $P$ and $F(H)$ commute with $\Pi_\Lambda$ by the exact spatial symmetry and the radial Dirichlet ball.

## Physical packet with narrow shape support

The accepted regular lift permits a unit physical packet $u=Jf$ with central energy $E_0=3/4$ and one charge $Q^2=H$. Narrow its slow Cartan cube to side

$$
\ell=R\,2^{-34},
\tag{3}
$$

keeping its center $A_*=T\otimes v$ at $|A_*|=R/2$, where $T$ is proportional to $\operatorname{diag}(1,-1,0)$ and $v$ is along a fixed spatial axis. The smaller cube stays inside the same accepted regular chart: $R/4<|A|<3R/4$ and the smallest root length is at least $R/16$. The exact fast cutoff still has $|Y|\le3/4$.

Take the normalized real product of first Dirichlet sine modes $b$ on the cube, $|p|=\sqrt{3/2}$, and a unit slow Clifford vector $v_p$ with $S_f(p)v_p=\sqrt{E_0}\,v_p$. Set $f=b e^{ip\cdot A}v_p$. The unchanged lift is an isometry and yields a physical form vector supported strictly in $B_R$. Its actual charge coefficients give

$$
\begin{aligned}
\|(Q-\sqrt{E_0})u\|
&\le\frac{3\pi}{\ell}
+2^{14}R^{-3/2}\|\nabla_A f\|+2^{26}R^{-1}\\
&\le\varepsilon,\qquad \varepsilon:=2^{40}/R.
\end{aligned}
\tag{4}
$$

Here $\|\nabla_A f\|^2=3/2+18\pi^2/\ell^2<4$, and $3\pi/\ell<2^{38}/R$. The deliberately enlarged constant in (4) pays the narrower cube. All the accepted gauge, density, fast and Clifford terms remain in the coefficient bound. No $L^2$ estimate for $(H-E_0)u$ is inferred.

## Disjoint physical rotation

Put $M=2^{25}+1$ and let $U$ be the physical Spin(9) action of rotation through $4\pi/M$ in a spatial plane containing the axis of $v$. Then $U^M=1$, including on spinorial components.

The vectors $u,Uu,\ldots,U^{M-1}u$ have disjoint physical supports. To see this after gauge identification, the distance between the gauge orbits of $A_*$ and its rotation by angle $\theta$ is

$$
\operatorname{dist}_{\rm gauge}(A_*,\operatorname{Rot}_\theta A_*)
=R\sin\!\left(\frac{\operatorname{dist}(\theta,\pi\mathbb Z)}2\right).
\tag{5}
$$

The formula follows by maximizing $\cos\theta\,\operatorname{tr}(TgTg^{-1})$; the extrema $\pm\|T\|^2$ are attained because $T$ and $-T$ are conjugate. Since $M$ is odd, distinct angles $4\pi j/M$ have distance at least $\pi/M$ modulo $\pi$. Equation (5) is therefore at least $R/M$. The physical packet lies within distance $\sqrt{18}\ell/2+3/4<R/(4M)$ of its center orbit, so these supports are disjoint. Consequently the $M$ rotated unit vectors are orthonormal.

Let $E_k$ be the spectral projectors of this finite cyclic action. Orthogonality gives

$$
\|E_ku\|^2
=\frac1M\sum_{j=0}^{M-1}e^{-2\pi i kj/M}\langle u,U^ju\rangle
=\frac1M.
\tag{6}
$$

On the full $\Lambda$ isotypic space the action has at most $d_\Lambda$ distinct cyclic characters, regardless of its multiplicity. Hence

$$
\boxed{\|\Pi_\Lambda u\|^2\le\frac{d_\Lambda}{M}<\frac15.}
\tag{7}
$$

No decomposition of the complete physical Hilbert space into ordinary types is computed. Only the dimension of the already specified omitted type enters this estimate.

## Filtered deficit

Define the unit physical vector

$$
v=\frac{(1-\Pi_\Lambda)u}{\|(1-\Pi_\Lambda)u\|}.
\tag{8}
$$

It is still supported in $B_R$ because spatial rotations preserve radius. The isotypic projection commutes with the Hamiltonian form, so

$$
q_H[v]\le\frac{(\sqrt{3/4}+\varepsilon)^2}{4/5}<1.
\tag{9}
$$

In particular $v$ is in the actual Dirichlet form domain on $B_S$, with the same form value. The spectral theorem for that Dirichlet operator gives

$$
\|(1-P)v\|^2\le\frac{q_H[v]}4<\frac14.
\tag{10}
$$

The bounded filter also stays close to its central value on this packet. For $\varphi(q)=F(q^2)$, direct differentiation gives $\sup_{q\in\mathbb R}|\varphi'(q)|<16$. One elementary bound splits $\lambda=q^2$ at two: below two, use $|x|e^{-x^2}\le1$ for $x=\lambda-3/4$; above two, use $x\ge\lambda/2$ and the maxima of $\lambda^{1/2}e^{-\lambda^2/4}$ and $\lambda^{5/2}e^{-\lambda^2/4}$. Thus (4) and the actual charge spectral theorem imply

$$
\|F(H)u-\tfrac34u\|\le16\varepsilon,\qquad
\|F(H)v-\tfrac34v\|
\le\frac{16\varepsilon}{\sqrt{4/5}}<18\varepsilon.
\tag{11}
$$

This uses only the charge residual; no second charge application is needed. The accepted bound $\|F(H)\|\le1$, together with (10), now gives

$$
\|F(H)Pv\|
\ge\frac34-18\varepsilon-\frac12>\frac18.
\tag{12}
$$

Both $P$ and $F(H)$ preserve $\Pi_\Lambda^\perp$. Therefore $P_{\rm rad}F(H)Pv=0$ under the stated restricted-radiation hypothesis. Testing the complete Hilbert–Schmidt operator in the single vector $v$ proves

$$
\boxed{
P_{\rm rad}\le\Pi_\Lambda
\quad\Longrightarrow\quad
\mathcal T_P(P_{\rm rad})\ge\frac1{64}>2^{-18030}.
}
\tag{13}
$$

The conclusion remains valid if the old-sector radiation projection is replaced by the entire absolutely continuous projection within that same type.

## Scope

The full source observation $P$, global filter $F(H)$ and all physical sectors are unchanged. Equation (13) quantifies the insufficiency of using only the established contact-sector radiation projection in that complete-source test. It is distinct from the earlier high-energy contamination of the unfiltered Hermite quotient: the present witness survives the actual physical energy filter near $3/4$.

Nothing here bounds the deficit from below after genuinely additional angular sectors are included in $P_{\rm rad}$. In particular it does not invalidate the complete filtered criterion, assert a point eigenstate, or show failure of asymptotic completeness. A successful radiation proof for that criterion still needs coverage and an aggregate approximation on the complete observation.

The separate functional-calculus attempt for $T_0$ supplied no completed-graph theorem. Divided differences control the leading map $p(A)g\mapsto18h^2Dp(A)[\alpha_1]g$ only. No bounded transfer to the literal inputs $\sum a_nP_{7,n}^*g$, or relative bound for the remaining ordered output terms, was obtained. The cutoff and cancellation problem in that route remains open; no additional finite-word calculation was used to claim otherwise.
