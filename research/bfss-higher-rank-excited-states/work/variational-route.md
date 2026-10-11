# Variational route

Date: 2026-10-12. Scope: the undeformed gauge-singlet Hamiltonian fixed in [the problem](../input/69-bfss-higher-rank-excited-states.md). The supplied SU(2) positive-state theorem and all-rank threshold theorem are accepted as inputs; this exploration does not audit them.

## Result

The obvious rotating-matrix construction has a quantitative escape obstruction. For SU(3), equal four-plane angular momenta produce a finite classical local minimum with energy coefficient approximately $3.779763$, while an SU(2)+1 escape configuration has coefficient approximately $3.571652$. Nine sets of angular-momentum ratios and 54 constrained numerical minimizations found no configuration below the corresponding escape coefficient. This is evidence against this particular variational construction, not a bound on the exact point spectrum or a global minimization theorem.

At $N\geq5$, four independent relative singleton coordinates can carry all four large tensor angular-momentum labels at energy tending to zero. High angular momentum by itself therefore supplies no positive threshold against which a positive trial energy could bind. A proof at those ranks needs an exact decoupling mechanism for embedded states, or another method not based solely on a variational energy below every breakup channel.

There are also exact, limited algebraic obstructions: supersymmetry does not raise energy; dilation of a threshold eigenvector cannot produce a nonzero-energy eigenvector; and no scalar first-order differential operator on the full coordinate core obeys a nonzero constant energy-raising commutator.

## Classical reduction

Take Hermitian generators $J_a$, $a=1,2,3$, in the irreducible $N$-dimensional SU(2) representation, normalized by

$$
[J_a,J_b]=i\epsilon_{abc}J_c,
\qquad \operatorname{Tr}(J_aJ_b)=c_N\delta_{ab},
\qquad c_N=\frac{N(N^2-1)}{12}.
$$

For the three-plane ansatz

$$
X_{2a-1}=r_a\cos\theta_a\,J_a,
\qquad X_{2a}=r_a\sin\theta_a\,J_a,
$$

the bosonic Hamiltonian in precisely the problem's normalization reduces to

$$
H_{\rm red}
=\frac{c_N}{2}\sum_a(\dot r_a^2+r_a^2\dot\theta_a^2)
+\frac{c_N}{2}\sum_{a<b}r_a^2r_b^2.
$$

The Gauss constraint holds termwise because the coordinate and momentum in each plane are proportional to the same color matrix. At fixed plane angular momenta $\ell_a=c_Nr_a^2\dot\theta_a$, the energy function is

$$
U_N(r;\ell)=\sum_a\frac{\ell_a^2}{2c_Nr_a^2}
+\frac{c_N}{2}\sum_{a<b}r_a^2r_b^2.
$$

For equal $\ell_a=J>0$, its symmetric minimum has

$$
r^6=\frac{J^2}{2c_N^2},
\qquad E_N^{(3)}(J)=\frac{9}{2^{5/3}}c_N^{-1/3}J^{4/3}.
$$

This calculation concerns a finite-dimensional classical ansatz. Its quantization is not a reducing subspace of the full BFSS Hilbert space. The leading energy scale is useful for testing a proposed binding mechanism, but is not an exact eigenvalue.

The rotating-ellipsoid literature performs semiclassical quantization of this ansatz and identifies the resulting states with candidate scattering resonances. It does not prove the present exact all-rank assertion; see [Savvidy, hep-th/0004113v2, §3–5](https://arxiv.org/html/hep-th/0004113v2). Classical fluctuation stability is a separate question, as studied in [Savvidy and Savvidy, hep-th/0009029](https://arxiv.org/abs/hep-th/0009029).

## Breakup comparison

If a partition $N=\sum_a n_a$ is artificially required to store all three equal angular momenta inside rotating blocks, the minimum over allocations $J=\sum_a J_a$ is

$$
\min_{J_a\geq0}\sum_a\frac{9}{2^{5/3}}c_{n_a}^{-1/3}J_a^{4/3}
=\frac{9}{2^{5/3}}\left(\sum_a c_{n_a}\right)^{-1/3}J^{4/3}.
$$

Here blocks of size one have no such internal rotation, and their allocation is zero. Since $c_N>\sum_a c_{n_a}$ for a nontrivial partition, the full irreducible rotator seems energetically favored. This comparison omits relative orbital angular momentum and is insufficient.

With $k$ separated clusters, there are $k-1$ independent relative position vectors. A fixed orbital angular momentum can be carried at separation $R$ with kinetic energy $O(J^2/R^2)$. At the classical level, the resulting angular-momentum two-form has rank at most $2(k-1)$. Thus three planes can be carried freely by four clusters, and four planes by five clusters. For fixed $J$, taking $R\to\infty$ removes this centrifugal cost.

This explains why fixing only the commuting rotation charges cannot force confinement: even one relative vector can have nonzero projections on several chosen rotation planes. The full rotation type, not merely its Cartan weights, must enter a quantum channel argument.

For SU(3), a three-plane full rotator with $\ell=(J,J,J)$ has

$$
E_3^{(3)}=\frac94J^{4/3}.
$$

An SU(2)+1 channel can carry one of those planes orbitally and the other two internally. Within the two-plane SU(2) ansatz, setting the third radius to zero gives

$$
E_2^{(2)}=\frac32c_2^{-1/3}J^{4/3}
=\frac32 2^{1/3}J^{4/3}
\approx1.889882J^{4/3},
$$

which lies below $2.25J^{4/3}$. The most immediate spherical SU(3) trial therefore has no favorable leading energy margin.

## Four-plane search

A better candidate would target a sequence of rotation types with four large labels, schematically $\lambda\sim(J,J,J,J)$. An SU(2)+1 channel would then need three large internal labels, rather than two. The three-plane SU(2) energy coefficient is

$$
\tau_{\rm cl}=\frac{9}{2^{4/3}}\approx3.571652366928449.
$$

This is a classical candidate channel coefficient, not an established asymptotic formula for the bottom of the exact symmetry-restricted essential spectrum. Proving that connection would be a separate necessary step even if a favorable classical trial existed.

To search beyond a fixed color embedding, let $A_1,\ldots,A_4\in\mathfrak{su}(3)$ be arbitrary traceless Hermitian matrices, with pairwise trace orthogonality. At an instant set $X_{2a-1}=A_a$, $X_{2a}=0$, $P_{2a-1}=0$, and $P_{2a}=\ell_a A_a/\operatorname{Tr}A_a^2$. Then Gauss law holds and the complete angular-momentum two-form has four desired plane entries and no cross entries. The exact classical energy at that instant is

$$
\mathcal E(A;\ell)=\sum_{a=1}^4\frac{\ell_a^2}{2\operatorname{Tr}A_a^2}
+\frac12\sum_{a<b}\|[A_a,A_b]\|_{\rm HS}^2,
\qquad \operatorname{Tr}(A_aA_b)=0\quad(a\ne b).
$$

There are 32 real matrix coefficients and six orthogonality constraints. The calculation does not constrain individual matrix norms, so radii vary freely. It fixes the bosonic angular two-form; it is not yet a construction of a state in a specified quantum Spin(9) isotypic subspace.

For a comparison channel, minimize the three-plane SU(2) expression with charges $\ell_2,\ell_3,\ell_4$, while $\ell_1\geq\ell_2\geq\ell_3\geq\ell_4$ is carried orbitally. In orthonormal SU(2) color generators, this is

$$
\tau_{\rm cl}(\ell_2,\ell_3,\ell_4)
=\inf_{s_i>0}\left[
\sum_{i=1}^3\frac{\ell_{i+1}^2}{2s_i^2}
+\sum_{i<j}s_i^2s_j^2\right].
$$

The search uses SLSQP, exact analytic energy and constraint gradients, and a fixed random seed. Each charge tuple has one explicit SU(2)⊕U(1) channel seed and five generic orthogonal color frames. The channel seed lets one radius escape instead of keeping the optimizer inside a finite local well.

| Charge tuple | Least finite stationary energy found | Behavior near the channel |
| --- | ---: | --- |
| $(1,1,1,1)$ | $3.779763149685$ | Energy approaches $3.571652366928$ from above |
| $(1,1,1,0.1)$ | $2.421516277237$ | No energy below channel value |
| $(1,1,1,0.3)$ | $2.753970483831$ | No energy below channel value |
| $(1,1,1,0.7)$ | $3.370864851377$ | No energy below channel value |
| $(3,1,1,1)$ | None found | Escape |
| $(3,2,1,1)$ | None found | Escape |
| $(10,1,1,1)$ | None found | Escape |
| $(3,3,1,1)$ | None found | Escape |
| $(3,3,3,1)$ | $12.149229914770$ | No energy below channel value |

For equal charges, the finite minimum is numerically $3\,2^{1/3}$, with four equal matrix norms $2^{-1/6}$. A preliminary run with numerical gradients and 12 generic starts found the same energy each time, with orthogonality residual at most $2.6\times10^{-11}$. Its raw output was not preserved; only a summary remains, so the retained 54-run calculation is the reproducible numerical evidence. Neither calculation proves the exact value, stability in the full classical phase space, or global optimality.

Near escape, SLSQP generally reaches an iteration limit or reports a rank-deficient constraint subproblem as one matrix norm grows. Those failures are retained in the raw output; they are not treated as converged finite extrema. No sampled energy falls below its channel comparator. None of these computations is an exact spectral calculation.

Reproduce the 54-start calculation with:

```sh
uv run --with numpy --with scipy python research/bfss-higher-rank-excited-states/work/rotator_probe.py
```

The source is [rotator_probe.py](rotator_probe.py); [rotator-result.json](rotator-result.json) preserves the normalization, seed, optimizer settings, all successful and failed runs, and a summary of the preliminary equal-charge observation. The unmodified stdout is [rotator-result.jsonl](rotator-result.jsonl). The executed command used the displayed unpinned `--with numpy --with scipy` arguments. Its resolved environment was uv 0.11.24, Python 3.14.6, NumPy 2.5.4, and SciPy 1.18.1; use `--with numpy==2.5.4 --with scipy==1.18.1` to preserve those package versions when replaying it.

## Algebraic obstruction

Write $h=T+V_4+V_1$, where $T=-\Delta/2$, the scalar bosonic potential has degree four, and the matrix-valued fermionic potential has degree one. These degrees refer to the exact undeformed operator.

### Supersymmetry

The physical supercharges commute with $h$, and their squares are proportional to $h$. They create partners of an existing positive-energy eigenvector, not a new energy. They annihilate a threshold state. At positive energy no nonzero eigenvector can be annihilated by a nonzero real Hermitian supercharge. Thus ordinary BPS protection of a positive-energy state is unavailable in this finite-rank relative model.

### Dilation

Let $D=(x\cdot p+p\cdot x)/2$ and $K=|x|^2/2$. On the compactly supported smooth coordinate core,

$$
[h,K]=-iD,
\qquad i[h,D]=2h-6V_4-3V_1.
$$

The extra multiplication operators prevent the usual $h,D,K$ oscillator ladder from closing.

There is a stronger exact statement. Let $\Omega\ne0$ satisfy $h\Omega=0$, and let $U_\lambda\Omega(x)=\lambda^{m/2}\Omega(\lambda x)$, where $m=9(N^2-1)$ and $\lambda>0$. Suppose $U_\lambda\Omega$ were an eigenvector of energy $E\ne0$. Conjugating its equation and subtracting $\lambda^2h\Omega=0$ gives

$$
\big[(\lambda^{-4}-\lambda^2)V_4
+(\lambda^{-1}-\lambda^2)V_1\big]\Omega=E\Omega.
$$

The bracket is a finite matrix-valued polynomial vanishing at $x=0$. Therefore its difference from $E\mathbf1$ is invertible on a neighborhood of zero, and $\Omega$ vanishes there. Elliptic unique continuation, or analytic regularity for this operator with polynomial coefficients, then gives $\Omega=0$, a contradiction. This argument uses the eigenvalue equations distributionally and does not require separate finite kinetic and potential expectations for the threshold state.

Thus the accepted all-rank zero mode cannot be converted into an excited eigenstate merely by changing its scale.

### Scalar differential ladder

For a scalar gauge-invariant polynomial $P$, distributional product differentiation gives

$$
h(P\Omega)=-\nabla P\cdot\nabla\Omega-\frac12(\Delta P)\Omega.
$$

The threshold equation alone supplies no simplification into a nonzero scalar multiple of $P\Omega$, and polynomial multiplication may also destroy square-integrability.

A related precise statement is that no nonzero scalar first-order operator $A=v(x)\cdot\nabla+a(x)$ on the full coordinate core satisfies $[h,A]=\omega A$ with constant $\omega\ne0$. Indeed:

1. The second-order coefficients force $v=Bx+b$, with $B^t=-B$.
2. The first-order coefficients give $-\nabla a=\omega v$. Integrability forces $B=0$, so $a=-\omega b\cdot x+c$.
3. The remaining identity is
   $$
   -b\cdot\nabla V_4-b\cdot\nabla V_1
   =-\omega^2 b\cdot x+\omega c.
   $$
   Its left side has degrees three and zero, while its right side has degrees one and zero. The degree-one part forces $b=0$, then $c=0$.

This excludes a conventional scalar creation-operator ansatz. It does not exclude matrix-valued or higher-order operators, or identities that hold only after gauge reduction.

## Next step

For SU(3), a useful remaining target would be a rigorous angular-momentum-dependent comparison with every SU(2)+1 channel, accompanied by a trial construction whose leading coefficient is strictly lower. The present rotating family has not supplied that margin, and the numerical search gives a concrete reason not to assume it exists. Proving a sharp classical inequality would clarify whether this entire four-plane ansatz is exhausted, but would not settle the original quantum question.

For higher rank with zero-threshold channels in the desired symmetry type, a positive trial energy cannot be isolated by ordinary min–max. An embedded-state construction must instead establish exact vanishing of the on-shell coupling to each open channel. In a Feshbach formulation the relevant positive operator is schematically

$$
\Gamma(E)=2\pi PHQ\,\delta(QHQ-E)\,QHP.
$$

An exact state requires a suitable vector in the kernel of this channel-width operator together with the real effective eigenvalue equation; a small nonzero width only suggests a resonance. No symmetry or algebraic identity establishing that kernel at every rank has emerged from this route. The higher-rank assertion remains unresolved here.
