# Stability of the high-energy breathing orbit

Date: 2026-10-13. Status: explicit classical linearization and exact scalar Floquet calculation; a numerical pilot checks the matrix decomposition and discriminant. This extends the trapped-orbit observation in [absence route](absence-route.md). It proves neither existence nor absence of a quantum eigenvalue.

Batch 032 continuation: [nonlinear breathing-core confinement](nonlinear-breathing-core.md) derives a positive averaged quartic shear energy and confinement for every prescribed polynomial time within an exact invariant bosonic ansatz. It also explains the five linear shear coordinates versus two generic reduced shape coordinates. This does not extend the conclusion to omitted BFSS modes or quantum point spectrum.

## Result

The SU(3) breathing orbit from the reducible $2+1$ embedding has genuine transverse exponential instability. Its off-block color-spin-$1/2$ perturbation contains eight real divergence-free configuration directions satisfying

\[
\ddot z-\frac14q(t)^2z=0.
\]

Over one full breathing period their Floquet multipliers are exactly $3+2\sqrt2$ and $3-2\sqrt2$. They survive the linear Gauss constraint, are orthogonal to gauge directions, and include tangents to exact Gauss-constrained initial data. The residual U(1) stabilizer makes the quotient singular; the eight-dimensional count is in the linear symplectic slice before its residual quotient, not a claim that the singular reduced space has eight independent canonical pairs.

For the principal SU(2) embedding in SU(3), every physical scalar block instead has a nontrivial Jordan monodromy with multiplier $+1$ over the full period. This is degenerate parabolic behavior, not strict elliptic stability. In particular, five shear blocks remain after removing the ordinary gauge, time, and rotation directions. Neither embedding supplies a nondegenerate elliptic orbit for the usual local elliptic-quasimode construction.

The same calculation classifies every SU(2) embedding: an adjoint half-integer color spin produces a physical hyperbolic channel; integer color spins produce Jordan endpoints. In particular the $2+1+\cdots+1$ embedding has $8(N-2)$ real hyperbolic configuration directions in its linear slice for every $N\ge3$.

## Background and normalization

Use the bosonic principal Hamiltonian of the specified BFSS operator,

\[
p(X,P)=\frac12\sum_I\operatorname{Tr}P_I^2
-\frac14\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2.
\]

The equations in temporal gauge and their constraint are

\[
\ddot X_I=-\sum_J[X_J,[X_J,X_I]],
\qquad G=\sum_I[X_I,\dot X_I]=0.
\]

Choose Hermitian SU(2) generators $[T_i,T_j]=i\epsilon_{ijk}T_k$ and set $X_i=qT_i$ for $i=1,2,3$, $X_a=0$ for $a=4,\ldots,9$. With amplitude one,

\[
\ddot q=-2q^3,\qquad q(0)=1,\quad\dot q(0)=0,
\qquad \dot q^2=1-q^4.
\]

Writing $K=K(1/2)$ for the complete elliptic integral,

\[
q(t)=\operatorname{cn}(\sqrt2t\mid1/2),
\qquad P=2\sqrt2K,
\qquad T=P/2=\sqrt2K.
\]

$P$ is the full phase-space period. The coefficient $q^2$ has period $T$. For amplitude $A>0$, $q_A(t)=Aq(At)$ and $P_A=P/A$, so the multipliers below are amplitude independent while exponential rates scale by $A$. The orbit energy is

\[
E=\frac12\left(\sum_i\operatorname{Tr}T_i^2\right)A^4.
\]

Thus $E=3A^4/4$ for the $2+1$ embedding and $E=3A^4$ for the principal SU(3) embedding. This stability statement applies at every positive energy in each family.

## Linearized flow and Gauss constraint

Write $X_i=qT_i+z_i$, $X_a=z_a$, and $L_i=[T_i,\cdot]$ on the complexified color algebra. The $L_i$ satisfy the usual Hermitian angular-momentum algebra. Direct differentiation of the equation of motion gives

\[
\ddot z_a+q^2L^2z_a=0,
\qquad
\ddot z_i+q^2\mathcal A_{ij}z_j=0,
\]

where

\[
\mathcal A_{ij}=L^2\delta_{ij}-L_iL_j+2i\epsilon_{ijk}L_k.
\]

For example, before commuting the $L_i$, the last two terms are $-L_jL_i+i\epsilon_{ijk}L_k$; their commutator supplies the second copy of the epsilon term. This fixes the sign responsible for the spin-$1/2$ instability.

Let $D z=\sum_iL_iz_i$. The linearized Gauss law is

\[
qD\dot z-\dot qDz=0.
\]

On a color-spin-$\ell$ summand, $L^2=\ell(\ell+1)$, and the active spatial index carries spin one. Set $(S_k)_{ij}=-i\epsilon_{ijk}$, so that $\mathcal A=L^2-LD-2S\cdot L$. Coupling these spins gives the complete block list:

| Direction | Total spin | Scalar coefficient $\lambda$ in $\ddot z+\lambda q^2z=0$ | Complex multiplicity per color-spin copy |
| --- | --- | --- | --- |
| Active, divergence free | $\ell+1$ | $\ell(\ell-1)$ | $2\ell+3$ |
| Active, longitudinal | $\ell$ | $2$ | $2\ell+1$ |
| Active, divergence free | $\ell-1$ | $(\ell+1)(\ell+2)$ | $2\ell-1$ |
| Each of the six perpendicular directions | $\ell$ | $\ell(\ell+1)$ | $2\ell+1$ |

The longitudinal line requires $\ell>0$; the $\ell-1$ line requires $\ell\ge1$. For $\ell=0$ only three free active and six free perpendicular modes occur. On the two divergence-free representations, $S\cdot L$ has eigenvalues $\ell$ and $-(\ell+1)$, respectively. On the longitudinal representation $z_i=L_i\phi$, it has eigenvalue $-1$, and $LDz=L^2z$, giving $\mathcal A z=2z$.

For $\ell>0$, Gauss gives $q\dot\phi-\dot q\phi=0$. Consequently the allowed longitudinal solution is $\phi=cq$, exactly an infinitesimal time-independent gauge transformation. Its other scalar solution violates Gauss. Removing the allowed gauge solution leaves no longitudinal physical pair. This argument extends through $q=0$ by smoothness; in phase space $\dot q\ne0$ there, so the gauge tangent does not disappear.

## Exact scalar monodromy

The following computation uses the exact quartic-oscillator trajectory, with no sinusoidal replacement or adiabatic approximation. For any real $\lambda$, let $M_T(\lambda)$ be the transfer matrix over the coefficient period. Its determinant is one and its discriminant is

\[
\boxed{\quad
\Delta_T(\lambda):=\operatorname{tr}M_T(\lambda)
=2\sqrt2\cos\left(\frac\pi4\sqrt{1+4\lambda}\right).
\quad}
\]

The right side is entire in $\lambda$, so the square-root notation has no branch ambiguity after taking the cosine, including at $\lambda=-1/4$.

To derive it, use $z(t)=Z(q(t))$ on a monotone quarter period. The scalar equation becomes

\[
(1-q^4)Z_{qq}-2q^3Z_q+\lambda q^2Z=0.
\]

Set $a=(1+\sqrt{1+4\lambda})/8$ and $b=(1-\sqrt{1+4\lambda})/8$. An even/odd basis at $q=0$ is

\[
f(q)={}_2F_1(a,b;3/4;q^4),
\qquad
g(q)=q\,{}_2F_1(a+1/4,b+1/4;5/4;q^4).
\]

At the turning point $q=1$, write $f=A_0+B_0\sqrt{1-q^4}+O(1-q^4)$ and $g=C_0+D_0\sqrt{1-q^4}+O(1-q^4)$. The hypergeometric connection coefficients are

\[
\begin{aligned}
A_0&=\frac{\Gamma(3/4)\Gamma(1/2)}{\Gamma(3/4-a)\Gamma(3/4-b)},&
B_0&=\frac{\Gamma(3/4)\Gamma(-1/2)}{\Gamma(a)\Gamma(b)},\\
C_0&=\frac{\Gamma(5/4)\Gamma(1/2)}{\Gamma(1-a)\Gamma(1-b)},&
D_0&=\frac{\Gamma(5/4)\Gamma(-1/2)}{\Gamma(a+1/4)\Gamma(b+1/4)}.
\end{aligned}
\]

All formulas with gamma poles are understood by the entire reciprocal gamma function. Since $q$ decreases from $1$ to $-1$ during $[0,T]$, even/odd parity and $\sqrt{1-q(t)^4}=2t+O(t^3)$ near the initial turning point give

\[
M_T=
\begin{pmatrix}A_0&-C_0\\-2B_0&2D_0\end{pmatrix}
\begin{pmatrix}A_0&C_0\\2B_0&2D_0\end{pmatrix}^{-1}.
\]

Abel's identity gives $W_q(f,g)=(1-q^4)^{-1/2}$, hence $A_0D_0-B_0C_0=-1/2$. Reflection of the gamma functions also gives

\[
\begin{aligned}
A_0D_0&=-2^{-1/2}\sin\pi(a+1/4)\sin\pi(b+1/4),\\
B_0C_0&=-2^{-1/2}\sin\pi a\sin\pi b.
\end{aligned}
\]

Using $a+b=1/4$, their sum is $-2^{-1/2}\cos\pi(a-b)$. Taking the trace proves the boxed formula. This supplies the scalar conclusion analytically; the pilot below is supplementary evidence.

The full orbit matrix is $M_P=M_T^2$. The required values are:

| $\lambda$ | $\Delta_T$ | Full-period behavior |
| --- | --- | --- |
| $-1/4$ | $2\sqrt2$ | Hyperbolic, multipliers $3\pm2\sqrt2$ |
| $0$ | $2$ | Nontrivial Jordan block at $+1$ |
| $3/4$ | $0$ | Exactly $M_P=-I$ |
| $2$ | $-2$ | Nontrivial Jordan block at $+1$ |
| $6$ | $-2$ | Nontrivial Jordan block at $+1$ |
| $12$ | $2$ | Nontrivial Jordan block at $+1$ |

For $\lambda=n(n+1)$, $n\ge0$, the endpoint is nonsemisimple because

\[
\Delta_T'(\lambda)
=-\frac{\sqrt2\pi}{2n+1}\sin\frac{\pi(2n+1)}4
=\pm\frac\pi{2n+1}\ne0.
\]

If $M_T=\pm I$, differentiating $\det M_T=1$ would force $\operatorname{tr}M_T'=0$, a contradiction. Squaring a nontrivial Jordan block retains a nonzero nilpotent part. Explicit edge solutions at $\lambda=2,6,12$ are $q$, $\dot q$, and $q\dot q$.

For the hyperbolic block the growth rate at amplitude one is

\[
\gamma=\frac{\log(1+\sqrt2)}{\sqrt2K(1/2)}
=0.336138154395886\ldots.
\]

## Reducible SU(3) embedding

Take $T_i=\operatorname{diag}(\sigma_i/2,0)$. The complexified adjoint decomposes as

\[
\mathfrak{su}(3)_{\mathbb C}=V_1\oplus V_{1/2}\oplus V_{1/2}\oplus V_0.
\]

The two half-spin copies are paired by Hermitian reality; their total real color dimension is four. Applying the block calculation and imposing linear Gauss gives:

| Origin | Real configuration dimension in the linear slice | $\lambda$ | Full-period behavior |
| --- | --- | --- | --- |
| Centralizer $V_0$, all nine directions | $9$ | $0$ | Free/Jordan |
| $V_1$, active spin two | $5$ | $0$ | Shear/Jordan |
| $V_1$, active spin zero | $1$ | $6$ | Radial/Jordan |
| $V_1$, six perpendicular directions | $18$ | $2$ | Rotation-containing/Jordan |
| Off-block $V_{1/2}$, active spin $3/2$ | $8$ | $-1/4$ | Hyperbolic |
| Off-block $V_{1/2}$, six perpendicular directions | $24$ | $3/4$ | $M_P=-I$ |

These dimensions sum to $65$. Seven gauge generators act nontrivially on the background, so the linear Gauss kernel modulo their gauge tangents has phase dimension $144-14=130$. The remaining U(1) is a stabilizer, whose moment map starts quadratically on this slice. A generic further symplectic quotient has phase dimension $128$; treating all $65$ pairs as independent smooth reduced coordinates would be incorrect.

The hyperbolicity is nevertheless present in admissible constrained perturbations. Write an off-block Hermitian profile as

\[
A_i=\begin{pmatrix}0_{2\times2}&u_i\\u_i^\dagger&0\end{pmatrix},
\qquad \sum_i\sigma_i u_i=0.
\]

This last condition is exactly $DA=0$ and selects spin $3/2$. For an explicit nonzero profile choose $u_1=(1,0)^T$, $u_2=(i,0)^T$, $u_3=0$. For any scalar $f,g$, initial data

\[
X_i=qT_i+\epsilon fA_i,
\qquad P_i=\dot qT_i+\epsilon gA_i
\]

satisfy the full nonlinear Gauss constraint exactly: the linear part is $(qg-\dot qf)DA=0$, and the quadratic part is $fg\sum_i[A_i,A_i]=0$. Choosing $(f,g)$ in the growing Floquet eigendirection realizes a physical infinitesimal instability. It is neither a gauge tangent nor a spatial rotation; its norm cannot be removed by the compact residual U(1). An $O(\epsilon^2)$ amplitude correction can fix the total energy without altering this linear conclusion.

The nine centralizer modes have an additional exact interpretation: adding $(c_I+t v_I)S$ for $S=\operatorname{diag}(1,1,-2)$ leaves all commutators with the embedded orbit unchanged. They are relative singleton motion, not the removed overall center of mass. Their existence supplies flat escape directions in addition to the hyperbolic ones.

## Principal SU(3) embedding and symmetry mode

For the irreducible three-dimensional SU(2) representation,

\[
\mathfrak{su}(3)_{\mathbb C}=V_1\oplus V_2.
\]

After Gauss and gauge removal, its complete count is:

| Origin | Real configuration dimension | $\lambda$ |
| --- | --- | --- |
| $V_1$, active spin two | $5$ | $0$ |
| $V_1$, active spin zero | $1$ | $6$ |
| $V_1$, six perpendicular directions | $18$ | $2$ |
| $V_2$, active spin three | $7$ | $2$ |
| $V_2$, active spin one | $3$ | $12$ |
| $V_2$, six perpendicular directions | $30$ | $6$ |

The sum is $64$, agreeing with $9\times8-8$ physical configuration degrees at the regular gauge orbit. Every scalar block has a Jordan monodromy at $+1$ over $P$. In particular no exponential instability follows at this linear order, but the flow is not uniformly bounded under repeated periods.

The familiar symmetry directions are visible explicitly. Time translation gives $z_i=\dot qT_i$ in the radial $\lambda=6$ block, and amplitude variation gives its secular companion $(q+t\dot q)T_i$. The eighteen rotations mixing $i=1,2,3$ with $a=4,\ldots,9$ give $z_a=q\omega_{ai}T_i$ in the $V_1$, $\lambda=2$ blocks. Rotations within the occupied three-plane coincide with embedded SU(2) gauge transformations; rotations within its six-dimensional complement act trivially. The five traceless symmetric profiles $z_i=S_{ij}T_j$ lie in $\lambda=0$. Their constant and linearly growing solutions are shear directions, independent of those symmetry modes.

## Extension to another rank

Decompose the defining SU(N) representation under the chosen embedding as $\bigoplus_r V_{j_r}$. A half-integer adjoint color spin occurs precisely when defining summands of integer and half-integer spin both occur, equivalently when the SU(2) block dimensions have mixed parity. For any such color spin:

* If $\ell=2k+1/2$, the active divergence-free families have $|\Delta_T|=2\sqrt2$ and the perpendicular family has $\Delta_T=0$.
* If $\ell=2k+3/2$, the perpendicular family has $|\Delta_T|=2\sqrt2$ and the active divergence-free families have $\Delta_T=0$.

An absent $\ell-1$ representation at $\ell=1/2$ does not affect the conclusion because the $\ell+1$ representation is present. All listed hyperbolic families are divergence free or perpendicular, so Gauss does not eliminate them. Their full-period multipliers again have magnitude $3\pm2\sqrt2$. Choosing one fixed Hermitian profile with proportional configuration and velocity perturbations gives exact constrained initial data as above. Thus mixed parity always gives actual physical transverse hyperbolicity, with residual-stabilizer counts interpreted in the slice.

If all defining blocks have the same parity, only integer color spins occur. Every nongauge scalar coefficient is $n(n+1)$ for an integer $n\ge0$, hence all such blocks are parabolic endpoints. This includes every principal embedding. It is a linear classification, with no claim of nonlinear stability.

For the simple $2+1+\cdots+1$ embedding, the off-block sector consists of $N-2$ paired doublets. Its active spin-$3/2$ part therefore has real dimension $8(N-2)$ and the same hyperbolic multipliers. This strengthens the earlier nontrapping obstruction while showing that this particular trapped family is unsuitable as an elliptic orbit.

## Source and numerical record

The integer-spin fluctuation coefficients already appear in Iizuka, Kabat, Roy, and Sarkar, [*Black Hole Formation in Fuzzy Sphere Collapse*, arXiv:1306.3256v2](https://arxiv.org/html/1306.3256v2), §2, equations (13), (17), (19), and (20). That paper considers an irreducible fuzzy sphere; its §5 resonance discussion uses an approximate oscillating background and includes back-reaction. The exact unbackreacted quartic trajectory and half-integer off-block extension are the scope of this calculation. Its exact Jordan endpoint result should not be identified with the paper's approximate Mathieu resonance claim. The derivation above does not rely on an adiabatic treatment of active modes.

Run the reproducible pilot with:

```sh
uv run research/bfss-higher-rank-excited-states/work/high-energy-orbit-probe.py
```

The [program](high-energy-orbit-probe.py) builds the full active $24\times24$ Hessian in a trace-orthonormal Hermitian SU(3) basis and restricts it to the nullspace of the linear color divergence. The computed divergence ranks are seven and eight for the reducible and principal embeddings, and the restricted spectra match the tables above. It separately integrates the scalar fundamental matrix with DOP853 at relative tolerances $10^{-9}$ and $2\times10^{-12}$. The [result](high-energy-orbit-result.json) records both runs and their determinant/trace defects; the largest fine-run discriminant error is $2.10\times10^{-12}$. This is a floating-point pilot, not an interval-certified numerical theorem; the exact derivation supplies the conclusion.

## Spectral boundary

The result narrows one high-energy construction route. Reducible mixed-parity breathing orbits are transversely hyperbolic; principal orbits are fully degenerate at this linear order. Other trapped trajectories, rotation-reduced constructions, and nonlinear normal forms remain unexamined. Classical instability does not exclude quantum point spectrum, and even a successful quasimode construction would not establish an exact embedded eigenvalue.

The fermionic coefficient is subprincipal in the high-energy rescaling. Its exact one-period transport on these orbits is treated separately in [breathing-orbit fermion transport](breathing-orbit-fermion-transport.md); that observation neither removes the bosonic instability nor supplies a quantum bound state. No all-rank conclusion for the stated BFSS point-spectrum question follows from this note.
