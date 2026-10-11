# SU(2) semiclassical angular lower bound

Date: 2026-10-12. Status: a new research derivation using the authorized SU(2) confinement proposition; not independently reviewed. This note obtains an explicit classical coefficient in a quantum high-weight lower bound. It does not construct an SU(3) eigenvector.

## Result

Let $e_2(\mu)=\inf\sigma(h_{2,\mu})$ for a nonzero physical ordinary Spin(9) sector. Suppose $k\to\infty$ and

$$
\frac{\mu^{(k)}}k\longrightarrow u=(u_1,u_2,u_3,0),
\qquad u_1\geq u_2\geq u_3\geq0,
\qquad u_2>0.
$$

Define the classical function

$$
F(u_1,u_2,u_3)
=\inf_{q_i\geq0}
\left[
\sum_{i=1}^3\frac{u_i^2}{2q_i}
+\sum_{i<j}q_iq_j
\right],
\tag{1}
$$

with $u_i^2/q_i=+\infty$ if $u_i>0=q_i$ and $0/0=0$. The exact classical angular/Gauss minimization is derived in [su2-classical-minimum.md](su2-classical-minimum.md). Then

$$
\boxed{
\liminf_{k\to\infty}\frac{e_2(\mu^{(k)})}{k^{4/3}}
\geq F(u_1,u_2,u_3).
}
\tag{2}
$$

The result allows integral or half-integral weights and bounded fermionic shifts. More generally, if a bounded sequence $\mu^{(k)}/k\to u$ has $u_2>0$ and bounded scaled energy, its fourth coordinate must tend to zero. This also follows from the classical moment constraints in the proof.

For ordinary SU(3) target weights $\lambda^{(k)}/k\to\Lambda$ with $\Lambda_3>0$, the exact exterior threshold from [su3-exterior-threshold.md](su3-exterior-threshold.md) consequently obeys

$$
\boxed{
\liminf_{k\to\infty}
\frac{\inf\sigma_{\rm ess}(h_{3,\lambda^{(k)}})}{k^{4/3}}
\geq F(\Lambda_2,\Lambda_3,\Lambda_4).
}
\tag{3}
$$

The same lower coefficient applies to the superspin $2+1$ channel model. The separately derived [exact-type quantum trial](su2-semiclassical-trial.md) now supplies the matching upper bound for integral SU(2) sequences with matching row parities, and for the ordinary SU(3) threshold in (3). Thus the ordinary SU(3) limit equals $F(\Lambda_2,\Lambda_3,\Lambda_4)$. No matching upper bound with a prescribed superspin and conjugation sign is asserted here. These are asymptotic statements without a claimed error rate.

## Normalization and classical constraint

For SU(2), use $t_a=\sigma_a/\sqrt2$ and real $9\times3$ arrays $Y,\Pi$. The bosonic classical energy in the specified normalization is

$$
H_{\rm cl}(Y,\Pi)
=\frac12\operatorname{Tr}(\Pi^t\Pi)
+V_4(Y),
\qquad
V_4(Y)=\sum_{i<j}q_iq_j,
$$

where $q_i$ are the eigenvalues of $Y^tY$. The gauge moment constraint is $Y^t\Pi=\Pi^tY$. The spatial moment map is

$$
\mathcal L(Y,\Pi)=Y\Pi^t-\Pi Y^t\in\mathfrak{so}(9)^*.
$$

If its nonnegative skew singular values are $u_1,u_2,u_3$, the sharp kinetic inequality is

$$
\operatorname{Tr}(\Pi^t\Pi)
\geq\sum_{i=1}^3\frac{u_i^2}{q_i}
$$

after decreasing rearrangement of the $q_i$. It is attained by $Y^a=\sqrt{q_a}e_{2a-1}$ and $\Pi^a=(u_a/\sqrt{q_a})e_{2a}$. These satisfy the Gauss constraint. Thus (1) is the exact constrained classical infimum, including the boundary where some $u_i$ vanish. In particular,

$$
F(a,b,0)=3\left(\frac{ab}{2}\right)^{2/3},
\qquad
F(a,a,a)=9\,2^{-4/3}a^{4/3}.
\tag{4}
$$

The function is continuous where $u_2>0$, coordinatewise nondecreasing, and homogeneous of degree $4/3$. These properties follow either from the exact minimization or the formulas in the classical note.

## Scaling and tightness

Write $h_2=-\tfrac12\Delta+V_4+V_F$, with $\|V_F(X)\|\leq C_F|X|$. This is the finite Clifford matrix bound of the supplied [SU(2) manuscript](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), equation `eq:fermion-bound`.

If the left side of (2) is infinite there is nothing to prove. Otherwise choose a subsequence realizing its finite lower limit. For sufficiently large $k$, the accepted confinement proposition makes the relevant sector compact with a positive ground energy. Choose a normalized vector $\Psi_k$ in its lowest eigenspace and then in a highest-weight line of its Spin(9) representation. The Hamiltonian commutes with rotations, so this choice does not change the energy.

Put

$$
X=k^{1/3}Y,\qquad \hbar=k^{-1},\qquad
u_k(Y)=k^{27/6}\Psi_k(k^{1/3}Y).
$$

The normalized form is exactly

$$
\frac{e_2(\mu^{(k)})}{k^{4/3}}
=\frac12\|\hbar\nabla u_k\|^2
+\int V_4(Y)|u_k(Y)|^2\,dY
+\hbar\int\langle u_k,V_F(Y)u_k\rangle\,dY.
\tag{5}
$$

Choose an integer $m_k<\mu^{(k)}_2-M$ with $m_k/k\to u_2$. Proposition `prop:confinement` gives

$$
q_2(\Psi_k)
\geq\frac14\|\nabla\Psi_k\|^2
+c_{m_k}\int |X||\Psi_k|^2,
\qquad
c_m=\frac{m+9}{3}-C.
$$

After the displayed scaling, this reads

$$
\frac{e_2(\mu^{(k)})}{k^{4/3}}
\geq\frac14\|\hbar\nabla u_k\|^2
+\frac{c_{m_k}}k\int |Y||u_k|^2.
\tag{6}
$$

The last coefficient tends to $u_2/3>0$. Hence the scaled position first moment and momentum second moment are uniformly bounded. In particular the states are tight in both position and semiclassical momentum. Also

$$
\left|\hbar\int\langle u_k,V_F(Y)u_k\rangle\right|
\leq C_F\hbar\int |Y||u_k|^2=O(\hbar).
\tag{7}
$$

It follows from (5) that the nonnegative bosonic potential expectation is bounded as well. The fermionic energy is subleading here because (6) proves the needed uniform position moment; dropping it without that estimate would not be justified near a valley.

## Semiclassical probability measure

After passing to a subsequence, the scalar trace of the finite-dimensional Clifford-valued states has a positive semiclassical measure $\nu$ on $T^*\mathbb R^{27}$. The standard construction is described in [Zworski, *Semiclassical Analysis*, Chapter 5, Theorem 5.2](https://math.jhu.edu/~lindblad/633/Zworski_final.pdf). Apply it componentwise and sum the resulting measures.

Here the measure has total mass one. Indeed, the position tail outside $|Y|\leq R$ is at most $C/R$ by (6), and the momentum tail outside $|\Pi|\leq P$ is at most $C/P^2$. Position and momentum cutoffs, or equivalently their positive coherent-state smoothing, therefore capture arbitrarily close to the full norm. No probability disappears at either infinity.

The nonnegative kinetic and potential terms give

$$
\int H_{\rm cl}(Y,\Pi)\,d\nu
\leq\liminf_k
\left[
\frac12\|\hbar\nabla u_k\|^2
+\int V_4(Y)|u_k|^2
\right].
\tag{8}
$$

One can obtain (8) by first truncating $|\Pi|^2$ and $V_4(Y)$ to bounded nonnegative smooth functions, taking the semiclassical limit, and then increasing the truncations. At a fixed compact scale the quantization errors tend to zero. The untruncated positive terms bound the truncated expectations, so no uncontrolled global second position moment is needed. Equation (7) then identifies the right side of (8) with the energy lower limit in (2).

## Exact angular and gauge support

The rotation generators have the form $J_A=L_A^{\rm orb}+S_A$, where $S_A$ are fixed finite Clifford matrices. The gauge generators similarly have a first-order orbital part and a fixed Clifford part. Multiplication by $\hbar$ makes every such matrix part $O(\hbar)$.

For a highest-weight vector,

$$
(\hbar J_{H_i}-\mu^{(k)}_i/k)u_k=0,
\qquad
\hbar J_{E_\alpha}u_k=0
\quad(\alpha\text{ a positive root}),
\qquad
\hbar G_a u_k=0.
\tag{9}
$$

The orbital principal symbols are respectively the Cartan, root, and gauge components of the classical moment maps. To determine support, multiply each equation by an arbitrary compactly supported phase-space test operator and pair with $u_k$. The symbol composition has an $o(1)$ error on that compact set; the coefficients of these first-order operators are linear in position. Passing to the measure gives

$$
(\mathcal L_{H_i}-u_i)\nu=0,
\qquad
\mathcal L_{E_\alpha}\nu=0,
\qquad
\mathcal G_a\nu=0.
\tag{10}
$$

The root symbols are complex linear combinations of real moment coordinates. Their real and imaginary parts therefore both vanish on the support. All non-Cartan spatial components vanish, while the four Cartan components are fixed by $u$. Thus (10) imposes the complete canonical angular two-form, not merely its quadratic Casimir. The gauge equations impose exactly $Y^t\Pi=\Pi^tY$.

For three color vectors, $\mathcal L=\sum_{a=1}^3Y^a\wedge\Pi^a$ has rank at most six. Consequently a unit-mass measure satisfying (10) cannot have a limiting fourth skew singular value $u_4>0$. For $u_4=0$, every point in its support satisfies the classical constraints used in (1). The exact classical inequality then gives $H_{\rm cl}\geq F(u_1,u_2,u_3)$ there. Combine total mass one, (7), and (8) to obtain (2).

## Minimum over allowed channels

Let $\lambda^{(k)}/k\to\Lambda$ with $\Lambda_3>0$. The ordinary $2+1$ threshold is the infimum of $e_2(\mu)$ over the allowed internal types. The finite relative Clifford factor and Spin(8) branching imply

$$
\mu_i\geq\lambda^{(k)}_{i+1}-2,
\qquad i=1,2,3.
\tag{11}
$$

For superspin the relative active Clifford factor has been removed; the corresponding shifts are zero. Both statements concern necessary conditions and remain valid after a color-conjugation restriction.

Consider a subsequence on which the threshold divided by $k^{4/3}$ has a finite lower limit. Choose admissible $\mu^{(k)}$ with energy within $o(k^{4/3})$ of that infimum. Equation (11) gives $\mu^{(k)}_2\geq c k$. The earlier [Casimir-confinement estimate](channel-analysis.md) gives, with constants independent of this chosen sequence,

$$
e_2(\mu)\geq c'\mu_1^{2/3}k^{2/3}
$$

once the weights are large. Hence $\mu^{(k)}_1/k$ is bounded. After another subsequence all scaled weights converge. The argument above forces their fourth limit to vanish and gives

$$
\liminf_k\frac{e_2(\mu^{(k)})}{k^{4/3}}
\geq F(u_1,u_2,u_3)
\geq F(\Lambda_2,\Lambda_3,\Lambda_4),
$$

using (11) and monotonicity of $F$. If the threshold lower limit is infinite, the same conclusion is automatic. This proves the asserted channel lower bound. For ordinary SU(3), $\lambda^{(k)}_3>4$ eventually, so the previously derived exact exterior equality turns it into (3).

## Consequence and boundary

For an equal-four-weight SU(3) target with $\Lambda=(1,1,1,1)$, equation (3) gives the explicit coefficient $9\,2^{-4/3}\approx3.5716524$. For a three-row target $\Lambda=(1,1,1,0)$, the corresponding coefficient is $3\,2^{-2/3}\approx1.8898816$. The latter explains why retaining all three large angular momenta inside one SU(2) block can compare against an unnecessarily expensive channel: the largest total plane can be carried by free relative motion.

A classical trial below this coefficient, followed by a controlled quantum construction, would be a plausible route to a strict spectral margin. The matching ordinary threshold upper bound in [su2-semiclassical-trial.md](su2-semiclassical-trial.md) now makes this a sharp leading comparison: a trial with a strictly higher coefficient cannot establish subthreshold binding through that asymptotic family. Equality of leading coefficients still leaves subleading terms and possible binding unresolved. No estimate here supplies the requested higher-rank positive eigenstates or an absence theorem.
