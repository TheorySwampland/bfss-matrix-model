# Comparable finite cluster

Date: 2026-10-16. Batch: 045. Status: a uniform finite-group clustering lemma, exact support decomposition, and a recentered moment estimate; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The compact tetrahedral spin-three critical link and the common perpendicular frame come from [comparable critical profile](perpendicular-varying-profile.md). This is a new finite-group and support argument; no old growth proof or certificate is rerun.

The companion [common-slice transfer](comparable-common-slice.md) supplies the actual physical domain and flat profile measure. Its half-density depends only on the perpendicular normal coordinates, so translation in the spin-three coordinates satisfies the measure condition used below.

## Result

Let a finite group $\Gamma$ act orthogonally on a Euclidean space $V$ and preserve a compact smooth embedded submanifold $\mathcal C\subset V$. For every $c\in\mathcal C$ and sufficiently small $\delta>0$, uniformly in $c$, the finite orbit $\Gamma c$ splits into clusters of the form $gHc$, with $H\le\Gamma$. Each cluster has a nearby center $gc_0\in\mathcal C$ fixed by its conjugate subgroup. The centers are separated by much more than their cluster diameters.

The scale is comparable to $\delta$ by constants depending only on the finite group. Consequently, strict support within $\delta$ of $\Gamma c$ admits a subgroup-equivariant decomposition whose cutoff derivatives vanish on the support. Both norm and the actual differential residual norm decompose exactly. This statement does not require the reach of an individual moving full symmetry orbit.

The finite group in the application is the **actual extended geometric action inherited by the common perpendicular slice**. The proper color normalizer gives an order-24 subgroup, but inherited conjugation or half-return operations can enlarge it, for example by $c\mapsto-c$. The lemma does not identify the full effective group with that order-24 subgroup. All constants below use $N=|\Gamma|$ for the actual finite action.

## Uniform scale and subgroup

Put

$$
N=|\Gamma|,\qquad q=32N,\qquad
\ell=\lfloor\log_2N\rfloor,\qquad C_\Gamma=q^\ell.
\tag{1}
$$

For $s>0$, form a graph on the distinct points of $\Gamma c$, joining two points when their distance is at most $s$. Let $\mathcal P_s$ be its connected-component partition, and let $\mathcal B_s$ be the component containing $c$. Define

$$
H_s=\{g\in\Gamma:gc\in\mathcal B_s\}.
$$

The group acts by graph automorphisms. If $h\in H_s$, then $h\mathcal B_s$ is the component containing $hc$, hence $h\mathcal B_s=\mathcal B_s$. It follows that $H_s$ is a subgroup, contains $\Gamma_c$, and

$$
\mathcal B_s=H_sc,\qquad
\mathcal P_s=\{gH_sc:gH_s\in\Gamma/H_s\}.
\tag{2}
$$

As $s$ increases the subgroups are nested. Every strict increase multiplies their order by at least two, so there can be at most $\ell$ strict increases. Among the $\ell+1$ intervals

$$
[q^j\delta,q^{j+1}\delta],\qquad 0\le j\le\ell,
$$

there is therefore one on which the two endpoint partitions agree. Choose such a $j$ and put

$$
\boxed{\quad
\sigma=q^j\delta\in[\delta,C_\Gamma\delta],\qquad
H=H_\sigma=H_{q\sigma}.
\quad}
\tag{3}
$$

The graph component $Hc$ has at most $N$ vertices. A shortest simple edge path between any two of them has at most $N-1$ edges, so

$$
\operatorname{diam}(Hc)\le d:=(N-1)\sigma.
\tag{4}
$$

Distinct components at scale $\sigma$ are still distinct at scale $q\sigma$. Every pair of vertices belonging to different components is consequently separated by more than $q\sigma$. Thus

$$
\boxed{\quad
\operatorname{diam}(gHc)\le(N-1)\sigma,
\qquad
\operatorname{dist}(gHc,g'Hc)>q\sigma
\quad(gH\ne g'H).
\quad}
\tag{5}
$$

These bounds hold even when stabilizers change or orbit points coincide. The graph is formed on distinct points, while the subgroup definition automatically includes every element fixing $c$.

## An exact critical center

Choose $\rho>0$ so that the nearest-point projection $\pi_{\mathcal C}$ is unique in the ambient $\rho$-neighborhood of $\mathcal C$. Such a uniform radius exists because $\mathcal C$ is compact and smoothly embedded. Locally it follows from the normal-coordinate inverse function theorem; compactness makes the local radii uniform and excludes distinct distant nearest points. Uniqueness and orthogonality of the group action imply

$$
\pi_{\mathcal C}(gx)=g\pi_{\mathcal C}(x),\qquad g\in\Gamma.
\tag{6}
$$

Fix the uniform smallness threshold

$$
0<\delta\le\delta_0:=\frac{\rho}{4NC_\Gamma}.
\tag{7}
$$

Average the cluster using its actual subgroup:

$$
a=\frac1{|H|}\sum_{h\in H}hc.
$$

Then $ha=a$ for $h\in H$, and $|a-c|\le d\le\rho/4$. The point

$$
\boxed{\quad c_0=\pi_{\mathcal C}(a)\in\mathcal C\quad}
\tag{8}
$$

is therefore well defined and fixed by $H$. Moreover,

$$
|c_0-c|\le|c_0-a|+|a-c|\le2d,
\qquad
|c_0-hc|\le2d\quad(h\in H).
\tag{9}
$$

The last inequality uses $hc_0=c_0$. The projection is important: the ambient average alone need not belong to the critical link, whereas $c_0$ is an exact member of it.

There is also a useful stronger stabilizer conclusion. If $gc_0=c_0$, then

$$
|gc-c|\le2|c-c_0|\le4d<q\sigma.
$$

Thus $gc$ lies in the same component as $c$ at scale $q\sigma$, and hence at scale $\sigma$. Therefore

$$
\Gamma_{c_0}=H.
\tag{10}
$$

In particular, different cluster cosets give different centers. Equations (5) and (9) yield

$$
|gc_0-g'c_0|>q\sigma-4d>(q-4N)\sigma
\quad(gH\ne g'H).
\tag{11}
$$

The radius-$4N\sigma$ balls about these centers are disjoint. Every point within distance $\delta$ of $gHc$ lies strictly inside the radius-$3N\sigma$ ball about $gc_0$, since

$$
\delta+2d\le(2N-1)\sigma<3N\sigma.
\tag{12}
$$

All constants are uniform in the moving point $c$, the subgroup $H$, and the cluster choice. Only the fixed compact link and finite group enter them.

## Exact support decomposition

Choose a smooth radial cutoff $\chi_H$ equal to one for $|x-c_0|\le3N\sigma$ and zero for $|x-c_0|\ge4N\sigma$. It is $H$ invariant. For each coset set

$$
\chi_{gH}(x)=\chi_H(g^{-1}x).
\tag{13}
$$

This is independent of the coset representative. Its supports are disjoint by (11). By (12), their sum is exactly one on a neighborhood of

$$
\{x:\operatorname{dist}(x,\Gamma c)\le\delta\}.
$$

Every transition region of every cutoff is disjoint from that set.

Let $u$ be a compact smooth full-fiber vector with strict support within this orbit neighborhood, and let $P$ be the actual local differential expression under consideration. Coefficients may be matrix valued and variable. Put $u_{gH}=\chi_{gH}u$. Since a smooth function and all its derivatives vanish outside its closed support, the differential cutoff commutator is exactly zero:

$$
\boxed{\quad [P,\chi_{gH}]u=0,\qquad
(P-\lambda)u_{gH}=\chi_{gH}(P-\lambda)u.
\quad}
\tag{14}
$$

The full Clifford multiplication term commutes with the scalar cutoff as well. No derivative-size estimate for $\chi_{gH}$ is needed. This is a strict-support statement; a small tail in a transition region would not give (14).

Disjointness now gives

$$
\|u\|^2=\sum_{gH}\|u_{gH}\|^2,
\qquad
\|(P-\lambda)u\|^2
=\sum_{gH}\|(P-\lambda)u_{gH}\|^2.
\tag{15}
$$

These equalities also hold with a group-invariant density, as in the common perpendicular slice.

Suppose the actual full stabilizer acts through the prescribed unitary Clifford covariance and induces the finite geometric action $\Gamma$. Let $\widehat H$ be the inverse image of $H$ in that stabilizer, retaining its connected kernel, central lift, and inherited unitary characters. Because $c_0$ is fixed by $H$, the recentered component is linearly $\widehat H$ equivariant. The other components are its translates by the actual unitary covariance operators. If $P$ is equivariant, every component has the same norm and residual norm. In particular,

$$
\frac{\|(P-\lambda)u\|}{\|u\|}
=\frac{\|(P-\lambda)u_H\|}{\|u_H\|}
\quad\hbox{for a nonzero equivariant vector}.
\tag{16}
$$

No representation of the full Clifford fiber is replaced by a scalar character unless that character is already part of the inherited domain. The scalar clustering uses the effective geometric action; the physical component uses its full stabilizer preimage.

## Scale and canonical moment

Here is the form useful for the large-radius normal profile. Let $L>0$, $M>0$, and suppose the profile coordinates are $z=(z_c,z_o)$, with strict support

$$
|z_o|\le M,\qquad
\operatorname{dist}(z_c,L\Gamma c_R)\le M,
\qquad c_R\in\mathcal C.
\tag{17}
$$

Apply the lemma with $\delta=M/L\le\delta_0$. The component centered at $Lc_0$ has

$$
|z_c-Lc_0|\le2NC_\Gamma M,
\qquad |z_o|\le M.
\tag{18}
$$

Its center shift from every original point of that cluster is at most $2NC_\Gamma M$. Thus the recentered component has bounded configuration support at scale $C M$, with a fixed constant depending only on $\Gamma$.

Use the rotation-invariant pure derivative seminorm

$$
S_j(u)^2=\sum_{i_1,\ldots,i_j}
\|D_{i_1}\cdots D_{i_j}u\|^2.
$$

Assume the original profile is normalized and $S_j(u)\le C_0M^j$ for $1\le j\le4$. Differentiating a component produces no cutoff terms, by the same support argument as (14). In the equivariant case the normalized component has the same rotation-invariant derivative seminorms as the whole vector: derivative supports are disjoint and the group action is orthogonal with unitary fiber action. Translation to $Lc_0$ also leaves these derivative norms unchanged. This statement is used in the flat unitary profile measure, or in the common-slice density when that density is independent of the translated $c$ coordinate.

Let $w$ denote all recentered coordinates and $Z=(w,D_w)$ the full list of canonical operators. Reordering a word of length $k\le4$ with $[D_i,w_j]=-i\delta_{ij}$ expresses it as a finite sum of $w^\alpha D^\beta$ with $|\alpha|+|\beta|\le k$. The support bound (18) and the pure derivative bounds give, for the normalized component $v$,

$$
\boxed{\quad
\left(\sum_{j=0}^k\ \sum_{i_1,\ldots,i_j}
\|Z_{i_1}\cdots Z_{i_j}v\|^2\right)^{1/2}
\le C_{\Gamma,C_0}(1+M)^k,
\qquad 0\le k\le4.
\quad}
\tag{19}
$$

For $M\ge1$, replace $(1+M)^k$ by $M^k$ at the cost of another fixed constant. Thus strict configuration support and pure derivative bounds become the full canonical moment bounds needed by the logarithmic commutator argument, after subgroup-compatible recentering. No state cutoff loss is introduced in this conversion.

## Perpendicular normalizer and application boundary

For the tripodal perpendicular profile, let $O_b$ be the off-diagonal subspace of $\operatorname{Sym}_0(3)$ and $D_b$ its diagonal complement. A proper color rotation stabilizing the perpendicular color range preserves $D_b$. It must permute the common eigendirections of the diagonal matrices, hence is a determinant-one signed permutation matrix. These form the proper octahedral group of order 24.

Conversely, every such color rotation acts orthogonally on $O_b$. Its action on the three occupied perpendicular spatial coordinates can be compensated by that same orthogonal matrix. If this occupied action reverses orientation, compensate its determinant on one unused spatial axis, so the complete six-dimensional spatial transformation lies in $\operatorname{SO}(6)$. Thus the order-24 subgroup comes from actual stabilizing color/spatial transformations, not an auxiliary action introduced for clustering.

The inherited conjugation and half-return identifications must also be retained when they act on the common slice. Any extra geometric involution, such as $c\mapsto-c$, is included in the actual finite group $\Gamma$ before applying (1). The tetrahedral critical link is preserved by these inherited actions. The unused connected spin rotations and all central or Clifford lift data are retained in the full preimage $\widehat H$, rather than discarded by taking the geometric quotient.

The proof only uses the fixed tubular neighborhood of the compact critical link $\mathcal C$. It neither assumes nor proves a uniform reach for each moving full symmetry orbit. The common perpendicular slice and its actual unitary differential transfer are separate inputs. Within that slice, (14)–(19) give the required exact finite-sheet decomposition, enhanced critical center, and moment conversion for subsequent operator estimates. They do not by themselves prove a global approximate-spectrum statement.
