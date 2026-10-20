# Finite observation capture obstruction

Date: 2026-10-20. Batch: 069. Status: two precise limitations on an adaptive attempt to certify its own exhaustive observation. The first applies to the actual BFSS operator. The second concerns what finite observation data and the exact symmetry algebra alone can determine; its modified operator is explicitly not asserted to be a BFSS Hamiltonian.

The unit [entry](../ENTRY.md) was read fully. The relevant accepted inputs are the actual separated-channel embedding in [fixed-rank bulk threshold source](fixed-rank-bulk-threshold-source.md), the [exact positive-energy Clifford decomposition](ordinary-superspin-threshold-relation.md#exact-operator-decomposition), and the exhaustive-observation requirement in [physical Gaussian moment certificate](physical-gaussian-moment-certificate.md). No old calculation or independent audit was repeated.

## Actual continuum obstruction

Let \(H=H_3\), and fix \(e>0\). The completely separated \(1+1+1\) channel gives normalized physical Weyl vectors

$$
u_j\rightharpoonup0,\qquad
\|(H-e)u_j\|\longrightarrow0.
\tag{1}
$$

One can use free-center packets in a regular separated cone, centered at a radius tending to infinity, with widths tending to infinity more slowly than that radius. Their fixed center momentum has kinetic energy \(e\). The actual normalized fast embedding, padded inside the cone and with the physical exchange convention, transfers the packets to the physical domain. Packet derivatives and the decaying embedding defects tend to zero. All center radii escape, giving weak convergence to zero. This is the usual actual fully separated Weyl construction; it requires no positive child eigenvalue.

For every compact observation operator \(C\), in particular a finite physical Hermite projection, (1) implies

$$
\|Cu_j\|\longrightarrow0,\qquad
\inf_{\substack{u\in D(H)\\\|u\|=1}}
\left(\|(H-e)u\|^2+\|Cu\|^2\right)=0.
\tag{2}
$$

Thus increasing a finite observation until a strictly positive global residual-plus-observation lower bound appears cannot terminate successfully at a positive continuum energy. This is not a conditioning issue in a finite matrix.

Bounded virial operators do not change the obstruction. For a bounded selfadjoint \(A\), define the commutator form on \(D(H)\) by its two bounded pairings with \(Hu\). Then

$$
\left|\langle u_j,i[H,A]u_j\rangle\right|
\le 2\|A\|\|(H-e)u_j\|
\longrightarrow0.
\tag{3}
$$

Any finite real linear combination of such forms, together with the terms in (2), consequently has no strictly positive lower bound on the full physical space. The same statement holds on any fixed open spectral band containing \(e\): apply a smooth spectral cutoff equal to one near \(e\) to (1), and normalize.

The higher cluster current used in the eigenstate moment theorem has growing coefficients before its bounded regularization is removed. Its positive mass estimate and source control are uniform in that regularization. Equation (3) does not apply uniformly to that family. This is exactly where information beyond a finite bounded stabilization enters the existing capture proof.

## Finite ordinary support

A physical Hermite frame of bosonic degree at most \(L\) has only finitely many ordinary Spin(9) types, with

$$
\lambda_1\le L+16
\quad\text{at rank three}.
\tag{4}
$$

Since \(H\) commutes with ordinary rotations, every full image \(H^jS\) has the same finite ordinary support. Computing arbitrarily many moments of this fixed frame does not enlarge its angular observation.

The exact positive-energy decomposition is

$$
\mathcal H_3^+=F_{256}\otimes\mathscr K,\qquad
H=1\otimes h,\qquad
U_J=U_F\otimes U_W.
\tag{5}
$$

The active module \(F=44\oplus84\oplus128\) has highest first coordinate \(2\). Thus the positive part of this frame has spectator support only in \(\sigma_1\le L+18\). Spectator types outside this finite set are invisible even after closing the frame under the full active Clifford algebra and spectral functions of \(H\).

For clarity, there is an exact data counterexample in this unobserved complement. Choose one nonzero high spectator type and a finite-dimensional invariant projection \(p\) in that type, with \(\operatorname{Ran}p\subset D(h)\). Such types exist because the physical bosonic angular representation is unbounded. For any prescribed \(e_0>0\), set

$$
\widetilde h=(1-p)h(1-p)+e_0p
=h-hp-ph+php+e_0p.
\tag{6}
$$

This is a bounded finite-rank selfadjoint perturbation on \(D(h)\), is nonnegative, commutes with spectator rotations, and has \(p\mathscr K\) as an eigenspace at \(e_0\). Extend it by the original operator on the zero-energy sector and put \(\widetilde H=1\otimes\widetilde h\) on (5). The unobserved type is reducing for both operators. Hence all full compressed moments of the original finite frame agree:

$$
S^*\widetilde H^{\,j}S=S^*H^jS,\qquad j\ge0.
\tag{7}
$$

The replacement also preserves the positive supersymmetry algebra: with the same active Clifford generators \(c_\alpha\), take
\(\widetilde Q_\alpha=c_\alpha\sqrt{\widetilde H}\).
Then
\(\{\widetilde Q_\alpha,\widetilde Q_\beta\}=2\delta_{\alpha\beta}\widetilde H\), with the same rotational covariance, and the inserted eigenspace contains complete 256-dimensional active multiplets.

The operator in (6) is generally nonlocal and is not the specified polynomial BFSS operator. It is a counterexample only to deducing exhaustive capture from the observed moments and symmetry algebra without using further information about that polynomial operator. At every finite stopping point, an adaptive scheme based only on finitely many finite-degree frames has the same limitation.

## Consequence

Neither a successful bounded global stabilization nor angular exhaustiveness can be inferred from the finite observation itself. An actual BFSS estimate controlling unobserved spatial and angular mass remains necessary. The explicit tensor-product constants in [complete child free division](complete-child-free-division.md) remove a source-division constant from that task, but their physical interface assembly is still required. No numerical capture fraction or point-spectrum conclusion follows from this note.
